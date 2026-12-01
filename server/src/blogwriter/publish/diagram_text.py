"""What a Mermaid diagram says in words: the alt text and the caption of its image.

The author's words win. ``accTitle: ...`` is the alt text and ``accDescr`` (one line, or a
``{ ... }`` block) the caption: Mermaid's own accessible title and description, which it also
writes into the SVG as ``<title>`` and ``<desc>``. Without ``accTitle`` the alt text is derived
from the source, deterministically and without a model: the diagram type, then its nodes along
its edges in source order, each edge's label in brackets after the node it leads to, a chain
continuing while the next edge starts where the last one ended, for example
``Flowchart: Agent → Gateway → Tool (allowed); Gateway → Audit log (denied)`` (``↔`` for a
two-way link, ``—`` for a line without an arrow; invisible ``~~~`` links are left out; an edge
to a subgraph names the subgraph's title). Sequence diagrams read the same way by their
messages (the message text is the label), state diagrams by their transitions (``[*]`` is Start
or End); other types give their kind and their ``title`` line. Without ``accDescr`` there is no
caption.

Both are plain text on one line (no control characters, white space collapsed, Mermaid's
``#amp;``/``#35;`` entities decoded as Mermaid draws them; a ``<`` only from an entity, a raw one
is dropped with the tags), at most :data:`MAX_ALT_CHARS` and :data:`MAX_CAPTION_CHARS`
characters; a derived alt text that is longer stops after the last step that fits, with `` …``.
The publish renderer and the article preview both call :func:`diagram_text` and escape the
words into the ``alt`` and ``title`` attributes, so the preview shows the published words; the
publish job screens them against the blocklist with the rest of the document. Pure and
CPU-bound, and bounded: the source is read up to :data:`MAX_SCAN_CHARS`, a statement up to
1,000 characters.
"""

from __future__ import annotations

import html
import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Final

__all__ = [
    "DEFAULT_DIAGRAM_ALT",
    "MAX_ALT_CHARS",
    "MAX_CAPTION_CHARS",
    "MAX_SCAN_CHARS",
    "DiagramText",
    "diagram_text",
]

DEFAULT_DIAGRAM_ALT: Final = "Diagram"
"""The alt text of a diagram whose type is not known (nothing else can be said about it)."""
MAX_ALT_CHARS: Final = 300
MAX_CAPTION_CHARS: Final = 500
MAX_SCAN_CHARS: Final = 8_000
"""Source read at most (the renderer refuses diagrams over 3,000 characters anyway)."""

_ELLIPSIS: Final = " …"
_UNNAMED: Final = "unnamed"
_STATEMENT_CHARS: Final = 1_000
_CONTROL_RE: Final = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029\ufeff\ufffe\uffff\ud800-\udfff]")
_SPACES_RE: Final = re.compile(r"\s+")
_ACC_TITLE_RE: Final = re.compile(r"^[ \t]*accTitle[ \t]*:[ \t]*(\S[^\n]*?)[ \t]*$", re.MULTILINE)
_ACC_DESCR_RE: Final = re.compile(
    r"^[ \t]*accDescr[ \t]*(?::[ \t]*([^\n]*?)[ \t]*$|\{([^}]*)\}?)", re.MULTILINE
)
_FRONTMATTER_RE: Final = re.compile(r"\A\s*---[ \t]*\n.*?\n---[ \t]*(?:\n|\Z)", re.DOTALL)
_COMMENT_RE: Final = re.compile(r"^[ \t]*%%[^\n]*$", re.MULTILINE)
_HEADER_RE: Final = re.compile(r"[ \t]*([A-Za-z][\w-]*)([^\n]*)")
_TITLE_RE: Final = re.compile(r"^[ \t]*title[ \t]+(\S[^\n]*)$", re.MULTILINE)

_KINDS: Final = {
    "flowchart": "Flowchart",
    "flowchart-elk": "Flowchart",
    "graph": "Flowchart",
    "sequenceDiagram": "Sequence diagram",
    "stateDiagram": "State diagram",
    "stateDiagram-v2": "State diagram",
    "classDiagram": "Class diagram",
    "classDiagram-v2": "Class diagram",
    "erDiagram": "Entity relationship diagram",
    "gantt": "Gantt chart",
    "pie": "Pie chart",
    "journey": "User journey",
    "gitGraph": "Git graph",
    "timeline": "Timeline",
    "quadrantChart": "Quadrant chart",
    "xychart-beta": "XY chart",
    "xychart": "XY chart",
    "requirementDiagram": "Requirement diagram",
    "C4Context": "C4 diagram",
    "C4Container": "C4 diagram",
    "C4Component": "C4 diagram",
    "C4Dynamic": "C4 diagram",
    "C4Deployment": "C4 diagram",
    "sankey-beta": "Sankey diagram",
    "sankey": "Sankey diagram",
    "block-beta": "Block diagram",
    "block": "Block diagram",
    "packet-beta": "Packet diagram",
    "packet": "Packet diagram",
    "kanban": "Kanban board",
    "radar-beta": "Radar chart",
    "treemap-beta": "Treemap",
    "mindmap": "Mind map",
    "architecture-beta": "Architecture diagram",
}

# --- Labels -------------------------------------------------------------------------------------

_BREAK_RE: Final = re.compile(r"<br\s*/?>", re.IGNORECASE)
_TAG_RE: Final = re.compile(r"</?[A-Za-z][^<>]*>")
#: Mermaid's entities, ``#35;`` and ``#amp;``, decoded in one pass (``#35;lt;`` is ``#lt;``).
_ENTITY_RE: Final = re.compile(r"#(?:(\d{1,7})|([A-Za-z][A-Za-z0-9]{1,31}));")
_ICON_RE: Final = re.compile(r"\bfab?:fa-[\w-]+")
_MARKDOWN_RE: Final = re.compile(r"\*\*|__|\*")

# --- Flowcharts ---------------------------------------------------------------------------------

_SKIPPED_FLOW: Final = frozenset(
    {"end", "direction", "classDef", "class", "style", "linkStyle", "click"}
)
_SUBGRAPH_RE: Final = re.compile(r"subgraph(?:[ \t]+(.*))?$")
_SUBGRAPH_TITLE_RE: Final = re.compile(r"([^\s\[]+)[ \t]*\[(.*)\][ \t]*$")
_ID_RE: Final = re.compile(r"[ \t]*(\w+(?:[-.]\w+)*)")
_SHAPE_DATA_RE: Final = re.compile(r"@\{([^}]*)\}")
_SHAPE_LABEL_RE: Final = re.compile(r"""label\s*:\s*(?:"([^"]*)"|'([^']*)'|([^,}]*))""")
_CLASS_SUFFIX_RE: Final = re.compile(r":::[\w-]+")
_AMPERSAND_RE: Final = re.compile(r"[ \t]*&")
#: Shape openers, longest first, and their closers (``None``: ``/]`` or ``\]``).
_SHAPES: Final[tuple[tuple[str, str | None], ...]] = (
    ("(((", ")))"),
    ("((", "))"),
    ("([", "])"),
    ("[[", "]]"),
    ("[(", ")]"),
    ("[/", None),
    ("[\\", None),
    ("{{", "}}"),
    ("[", "]"),
    ("(", ")"),
    ("{", "}"),
    (">", "]"),
)
_SLANTED_CLOSE_RE: Final = re.compile(r"[/\\]\]")
_ARROW: Final = r"-{2,}[>ox]|-{3,}|={2,}[>ox]|={3,}|-\.+-[>ox]?|~{3,}"
#: A quoted edge text may hold what would otherwise end it (``|``, an arrow).
_QUOTED: Final = r'"[^"]*"'
_LINK_RE: Final = re.compile(
    rf"""[ \t]*(?:
        (?P<arrow>[<ox]?(?:{_ARROW}))
      | (?P<open>[<ox]?(?:--|==|-\.))[ \t]*
        (?P<text>(?:{_QUOTED}|[^-=.|\s"])(?:{_QUOTED}|[^|"])*?)[ \t]*
        (?P<close>-{{2,}}[>ox]|-{{3,}}|={{2,}}[>ox]|={{3,}}|\.+-+[>ox]?)
    )(?:[ \t]*\|(?P<piped>(?:{_QUOTED}|[^|"])*)\|)?""",
    re.VERBOSE,
)

# --- Sequence and state diagrams ----------------------------------------------------------------

_SKIPPED_SEQUENCE: Final = frozenset(
    {
        "note", "loop", "alt", "else", "opt", "par", "and", "critical", "option", "break",
        "rect", "end", "activate", "deactivate", "autonumber", "box", "create", "destroy",
        "links", "link", "title", "properties", "details",
    }
)  # fmt: skip
_PARTICIPANT_RE: Final = re.compile(
    r"^(?:participant|actor)[ \t]+(.+?)(?:[ \t]+as[ \t]+(.+?))?[ \t]*$"
)
_MESSAGE_RE: Final = re.compile(
    r"^([^\s:+-][^:\n]*?)[ \t]*(<<-->>|<<->>|-->>|->>|-->|->|--x|-x|--\)|-\))[ \t]*[+-]?"
    r"[ \t]*([^:\n]+?)[ \t]*(?::(.*))?$"
)
_STATE_ALIAS_RE: Final = re.compile(r'^state[ \t]+"([^"]*)"[ \t]+as[ \t]+([\w.-]+)')
_TRANSITION_RE: Final = re.compile(
    r"^(\[\*\]|[\w.-]+)[ \t]*-->[ \t]*(\[\*\]|[\w.-]+)[ \t]*(?::(.*))?$"
)


@dataclass(frozen=True, slots=True)
class DiagramText:
    """The words of a diagram's image."""

    alt: str
    """``accTitle``, else derived from the source; never empty."""
    caption: str
    """``accDescr``, else ``""`` (the page then shows no caption)."""


@dataclass(slots=True)
class _Graph:
    """Nodes in order of first appearance, their labels and the edges in source order."""

    labels: dict[str, str] = field(default_factory=dict[str, str])
    named: set[str] = field(default_factory=set[str])
    """The nodes the source gave a label (the others show their id)."""
    edges: list[tuple[str, str, str, str]] = field(default_factory=list[tuple[str, str, str, str]])
    """``(start, stop, arrow, label)``; ``label`` is ``""`` for an edge without text."""

    def node(self, node_id: str, label: str | None = None) -> str:
        """Register ``node_id`` (a later label wins, as in Mermaid; without one, the id is the
        label, as plain text) and return it."""
        if label:
            self.labels[node_id] = label
            self.named.add(node_id)
        elif node_id not in self.labels:
            self.labels[node_id] = _label(node_id) or _UNNAMED
        return node_id


def diagram_text(source: str) -> DiagramText:
    """The alt text and caption of the diagram whose Mermaid source is ``source``."""
    text = source[:MAX_SCAN_CHARS].replace("\r\n", "\n").replace("\r", "\n")
    title = _ACC_TITLE_RE.search(text)
    alt = _plain(title.group(1)) if title is not None else ""
    if len(alt) > MAX_ALT_CHARS:
        alt = _clip(alt, MAX_ALT_CHARS)
    descr = _ACC_DESCR_RE.search(text)
    caption = ""
    if descr is not None:
        caption = _plain(descr.group(1) if descr.group(1) is not None else descr.group(2) or "")
        if len(caption) > MAX_CAPTION_CHARS:
            caption = _clip(caption, MAX_CAPTION_CHARS)
    return DiagramText(alt=alt or _derived_alt(text), caption=caption)


# --------------------------------------------------------------------------------------------
# Plain text
# --------------------------------------------------------------------------------------------


def _plain(raw: str) -> str:
    """One line of plain text as Mermaid draws it: a raw ``<`` dropped (all that is left of
    markup), Mermaid's entities decoded (:func:`_entity`; a decoded ``<`` stays, as the words
    are escaped into an attribute), control characters dropped, white space collapsed."""
    decoded = _ENTITY_RE.sub(_entity, raw.replace("<", " "))
    return _SPACES_RE.sub(" ", _CONTROL_RE.sub(" ", decoded)).strip()


def _clip(text: str, limit: int) -> str:
    """``text`` cut to at most ``limit`` characters at a word, ending in ``…``."""
    cut = text[: limit - 1]
    space = cut.rfind(" ")
    if space > limit // 2:
        cut = cut[:space]
    return cut.rstrip(" ,;:") + "…"


def _entity(match: re.Match[str]) -> str:
    """One of Mermaid's entities as Mermaid draws it (it writes ``#35;`` and ``#amp;`` into the
    SVG as ``&#35;`` and ``&amp;``): the code point, or HTML's character of that name; a name
    HTML does not know stays as it was written."""
    number, name = match.group(1), match.group(2)
    if number is not None:
        code = int(number)
        return chr(code) if 0 < code <= 0x10FFFF else " "
    decoded = html.unescape(f"&{name};")
    return match.group(0) if decoded == f"&{name};" else decoded


def _label(raw: str) -> str:
    """A label as the reader sees it: quotes around it dropped, ``<br>`` a space, tags, icons
    and Markdown emphasis dropped, then plain text (:func:`_plain`: entities decoded)."""
    text = raw.strip()
    if len(text) >= 2 and text[0] == text[-1] == '"':
        text = text[1:-1].strip()
    if len(text) >= 2 and text[0] == text[-1] == "`":  # a Markdown string
        text = _MARKDOWN_RE.sub("", text[1:-1])
    text = _BREAK_RE.sub(" ", text)
    text = _TAG_RE.sub("", text)
    text = _ICON_RE.sub("", text)
    return _plain(text)


# --------------------------------------------------------------------------------------------
# Derived alt text
# --------------------------------------------------------------------------------------------


def _without_directives(text: str) -> str:
    """``text`` without ``%%{ ... }%%`` directives (one pass, linear; an unclosed one runs to
    the end)."""
    parts: list[str] = []
    position = 0
    while (start := text.find("%%{", position)) != -1:
        parts.append(text[position:start])
        end = text.find("}%%", start + 3)
        if end == -1:
            return "".join(parts)
        position = end + 3
    parts.append(text[position:])
    return "".join(parts)


def _body(text: str) -> str:
    """The source without front matter, directives, comments and the accessibility lines."""
    text = _FRONTMATTER_RE.sub("", text, count=1)
    text = _without_directives(text)
    text = _ACC_DESCR_RE.sub("", text)
    text = _ACC_TITLE_RE.sub("", text)
    return _COMMENT_RE.sub("", text)


def _derived_alt(text: str) -> str:
    body = _body(text).lstrip()
    header = _HEADER_RE.match(body)
    if header is None:
        return DEFAULT_DIAGRAM_ALT
    keyword = header.group(1)
    kind = _KINDS.get(keyword)
    if kind is None:
        return DEFAULT_DIAGRAM_ALT
    rest = body[header.end(2) :]
    graph: _Graph | None = None
    if keyword in ("flowchart", "flowchart-elk", "graph"):
        # ``graph TD; A-->B``: statements may follow the direction on the header line.
        first = header.group(2).strip().split(";", 1)
        graph = _flowchart((first[1] if len(first) > 1 else "") + "\n" + rest)
    elif keyword == "sequenceDiagram":
        graph = _sequence(rest)
    elif keyword in ("stateDiagram", "stateDiagram-v2"):
        graph = _states(rest)
    if graph is not None:
        return _describe(kind, _chains(graph))
    title = _TITLE_RE.search(body)
    inline = header.group(2).strip()
    if title is None and keyword == "pie" and inline.startswith("title "):
        name = _label(inline.removeprefix("title "))
    else:
        name = _label(title.group(1)) if title is not None else ""
    return _describe(kind, [[name]] if name else [])


def _chains(graph: _Graph) -> list[list[str]]:
    """Labels along the edges, ``[label, arrow, label, ...]`` per chain (an edge's own label in
    brackets after the node it leads to), then lone nodes."""
    chains: list[list[str]] = []
    end: str | None = None
    linked: set[str] = set()
    for start, stop, arrow, label in graph.edges:
        target = f"{graph.labels[stop]} ({label})" if label else graph.labels[stop]
        if chains and end == start:
            chains[-1] += [arrow, target]
        else:
            chains.append([graph.labels[start], arrow, target])
        end = stop
        linked.update((start, stop))
    chains.extend([label] for node, label in graph.labels.items() if node not in linked)
    return chains


def _describe(kind: str, chains: Sequence[Sequence[str]]) -> str:
    """``Kind: a → b → c; b → d``; a text over :data:`MAX_ALT_CHARS` stops after the last step
    that fits with `` …`` (a first label that does not fit is cut)."""
    head = kind + ":" if chains else kind
    pieces: list[str] = []
    for number, chain in enumerate(chains):
        pieces.append(("; " if number else " ") + chain[0])
        pieces += [f" {chain[i]} {chain[i + 1]}" for i in range(1, len(chain) - 1, 2)]
    if len(head) + sum(len(piece) for piece in pieces) <= MAX_ALT_CHARS:
        return head + "".join(pieces)
    text = head
    budget = MAX_ALT_CHARS - len(_ELLIPSIS)
    for piece in pieces:
        if len(text) + len(piece) > budget:
            if text == head:  # not even the first label fits: cut it
                return _clip(text + piece, MAX_ALT_CHARS)
            break
        text += piece
    return text + _ELLIPSIS


def _statements(body: str, *, multiline: bool = False) -> list[str]:
    """Lines split at ``;`` outside quotes and brackets (each cut to 1,000 characters). With
    ``multiline`` (flowcharts, whose labels may run over lines), a ``"..."`` string or a
    ``"`...`"`` Markdown string goes on past a line break, which becomes a space in it; else a
    string ends with its line."""
    out: list[str] = []
    part: list[str] = []
    depth = 0
    closer = ""  # what ends the open string; "" outside one
    index, size = 0, len(body)
    while index < size:
        char = body[index]
        if closer:
            if body.startswith(closer, index):
                part.append(closer)
                index += len(closer)
                closer = ""
                continue
            if char != "\n" or multiline:
                part.append(" " if char == "\n" else char)
                index += 1
                continue
            closer = ""
        if char == "\n" or (char == ";" and depth == 0):
            out.append("".join(part))
            part = []
            if char == "\n":
                depth = 0
            index += 1
            continue
        if char == '"':
            opener, closer = ('"`', '`"') if body.startswith('"`', index) else ('"', '"')
            part.append(opener)
            index += len(opener)
            continue
        if char in "[({":
            depth += 1
        elif char in "])}":
            depth = max(0, depth - 1)
        part.append(char)
        index += 1
    out.append("".join(part))
    return [statement.strip()[:_STATEMENT_CHARS] for statement in out if statement.strip()]


def _first_word(statement: str) -> str:
    return re.split(r"[\s:;]", statement, maxsplit=1)[0]


def _flowchart(body: str) -> _Graph:
    graph = _Graph()
    titles: dict[str, str] = {}
    for statement in _statements(body, multiline=True):
        word = _first_word(statement)
        if word == "subgraph":
            _subgraph(statement, titles)
            continue
        if word in _SKIPPED_FLOW:
            continue
        groups: list[list[str]] = []
        links: list[tuple[str, str]] = []
        position = 0
        while True:
            group, position = _node_group(graph, statement, position)
            if not group:
                break
            groups.append(group)
            link = _LINK_RE.match(statement, position)
            if link is None:
                break
            arrow = _arrow(link.group("arrow") or link.group("open") + link.group("close"))
            text = link.group("piped") if link.group("piped") is not None else link.group("text")
            links.append((arrow, _label(text) if text else ""))
            position = link.end()
        for index, (arrow, label) in enumerate(links[: len(groups) - 1]):
            if arrow:
                graph.edges.extend(
                    (start, stop, arrow, label)
                    for start in groups[index]
                    for stop in groups[index + 1]
                )
    for node_id, title in titles.items():  # an edge to a subgraph names its title
        if node_id in graph.labels and node_id not in graph.named:
            graph.labels[node_id] = title
    return graph


def _subgraph(statement: str, titles: dict[str, str]) -> None:
    """Record the title of ``subgraph id [title]`` (``subgraph id`` is titled by its id; a
    title with spaces and no id names a subgraph no edge can point at)."""
    found = _SUBGRAPH_RE.match(statement)
    rest = (found.group(1) or "").strip() if found is not None else ""
    titled = _SUBGRAPH_TITLE_RE.match(rest)
    if titled is not None:
        title = _label(titled.group(2))
        if title:
            titles[titled.group(1)] = title


def _arrow(link: str) -> str:
    """``→``, ``↔`` (both ends marked), ``—`` (no arrow head) or ``""`` (invisible)."""
    if link.startswith("~"):
        return ""
    head = link[-1] in ">ox"
    tail = link[0] in "<ox"
    if head and tail:
        return "↔"
    return "→" if head else "—"


def _node_group(graph: _Graph, statement: str, position: int) -> tuple[list[str], int]:
    """The nodes of ``a & b & c`` from ``position``, and where the group ends."""
    nodes: list[str] = []
    while True:
        node = _node(graph, statement, position)
        if node is None:
            return nodes, position
        nodes.append(node[0])
        position = node[1]
        more = _AMPERSAND_RE.match(statement, position)
        if more is None:
            return nodes, position
        position = more.end()


def _node(graph: _Graph, statement: str, position: int) -> tuple[str, int] | None:
    """One node (``id``, ``id[label]``, ``id@{ label: ... }``...), registered in ``graph``."""
    found = _ID_RE.match(statement, position)
    if found is None:
        return None
    node_id, position = found.group(1), found.end()
    label: str | None = None
    data = _SHAPE_DATA_RE.match(statement, position)
    if data is not None:
        position = data.end()
        shape_label = _SHAPE_LABEL_RE.search(data.group(1))
        if shape_label is not None:
            label = _label(next(g for g in shape_label.groups() if g is not None))
    else:
        shaped = _shape(statement, position)
        if shaped is not None:
            raw, position = shaped
            label = _label(raw)
    suffix = _CLASS_SUFFIX_RE.match(statement, position)
    if suffix is not None:
        position = suffix.end()
    return graph.node(node_id, label), position


def _shape(statement: str, position: int) -> tuple[str, int] | None:
    """The label of a shape that opens at ``position`` (``[...]``, ``("...")``...) and where the
    shape ends; an unclosed shape runs to the end of the statement. A ``"`...`"`` Markdown
    string's label keeps its backticks (:func:`_label` reads them)."""
    for opener, closer in _SHAPES:
        if not statement.startswith(opener, position):
            continue
        inner = position + len(opener)
        text_start = inner + len(statement[inner:]) - len(statement[inner:].lstrip())
        if statement.startswith('"', text_start):
            if statement.startswith('"`', text_start):
                tick = statement.find('`"', text_start + 2)
                quote_end = tick + 1 if tick != -1 else -1
            else:
                quote_end = statement.find('"', text_start + 1)
            if quote_end != -1:
                close = _closer(statement, quote_end + 1, closer)
                end = close[1] if close is not None else len(statement)
                return statement[text_start + 1 : quote_end], end
        close = _closer(statement, inner, closer)
        if close is None:
            return statement[inner:], len(statement)
        return statement[inner : close[0]], close[1]
    return None


def _closer(statement: str, position: int, closer: str | None) -> tuple[int, int] | None:
    """Where the shape's closer (``None``: ``/]`` or ``\\]``) starts and ends."""
    if closer is None:
        found = _SLANTED_CLOSE_RE.search(statement, position)
        return (found.start(), found.end()) if found is not None else None
    index = statement.find(closer, position)
    return (index, index + len(closer)) if index != -1 else None


def _sequence(body: str) -> _Graph:
    graph = _Graph()
    for statement in _statements(body):
        word = _first_word(statement)
        if word.lower() in _SKIPPED_SEQUENCE:
            continue
        participant = _PARTICIPANT_RE.match(statement)
        if participant is not None:
            name = _SHAPE_DATA_RE.sub("", participant.group(1)).strip()
            graph.node(name, _label(participant.group(2) or name))
            continue
        message = _MESSAGE_RE.match(statement)
        if message is not None:
            start = graph.node(message.group(1).strip())
            stop = graph.node(message.group(3).strip())
            arrow = "↔" if message.group(2).startswith("<<") else "→"
            graph.edges.append((start, stop, arrow, _label(message.group(4) or "")))
    return graph


def _states(body: str) -> _Graph:
    graph = _Graph()
    for statement in _statements(body):
        alias = _STATE_ALIAS_RE.match(statement)
        if alias is not None:
            graph.node(alias.group(2), _label(alias.group(1)))
            continue
        transition = _TRANSITION_RE.match(statement)
        if transition is None:
            continue
        start, stop = transition.group(1), transition.group(2)
        graph.edges.append(
            (
                graph.node("[*] start", "Start") if start == "[*]" else graph.node(start),
                graph.node("[*] end", "End") if stop == "[*]" else graph.node(stop),
                "→",
                _label(transition.group(3) or ""),
            )
        )
    return graph
