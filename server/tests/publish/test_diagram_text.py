"""The words of a diagram's image: ``accTitle``/``accDescr`` first, else an alt text derived
from the source (deterministic, no model), plain text within its limits."""

from __future__ import annotations

import random
import re
from pathlib import Path
from typing import Final

import pytest

from blogwriter.publish.diagram_text import (
    DEFAULT_DIAGRAM_ALT,
    MAX_ALT_CHARS,
    MAX_CAPTION_CHARS,
    MAX_SCAN_CHARS,
    DiagramText,
    diagram_text,
)

CORPUS_DIR: Final = Path(__file__).resolve().parents[3] / "contracts" / "fixtures" / "corpus"
FULL_ARTICLE: Final = (CORPUS_DIR / "17-full-article.md").read_text(encoding="utf-8")
NOT_PLAIN: Final = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029\ufeff<]")


def corpus_diagram() -> str:
    start = FULL_ARTICLE.index("```mermaid\n") + len("```mermaid\n")
    return FULL_ARTICLE[start : FULL_ARTICLE.index("```", start)]


# --- The author's words ----------------------------------------------------------------------


def test_the_accessible_title_and_description_are_the_alt_text_and_caption() -> None:
    source = (
        "flowchart TD\n  accTitle: Every tool call gets its own token\n"
        "  accDescr: The gateway trades its identity for a one-call token.\n  A --> B\n"
    )
    assert diagram_text(source) == DiagramText(
        alt="Every tool call gets its own token",
        caption="The gateway trades its identity for a one-call token.",
    )


def test_a_description_block_becomes_one_line() -> None:
    source = (
        "sequenceDiagram\n  accTitle : Tokens per call\n  accDescr {\n    First line,\n"
        "      second line.\n  }\n  A->>B: hi\n  accDescr: a later one is ignored\n"
    )
    assert diagram_text(source) == DiagramText("Tokens per call", "First line, second line.")


def test_without_a_description_there_is_no_caption() -> None:
    assert diagram_text("flowchart TD\n  accTitle: Claim\n  A --> B\n").caption == ""
    assert diagram_text("flowchart TD\n  accDescr:\n  A --> B\n").caption == ""


def test_the_authors_words_become_plain_text_within_their_limits() -> None:
    source = (
        'flowchart TD\n  accTitle: Token "exchange" <flow>\u2028 \t and\u00a0 more\n'
        f"  accDescr: {'word ' * 200}\n  A --> B\n"
    )
    text = diagram_text(source)
    assert text.alt == 'Token "exchange" flow> and more'
    assert len(text.caption) <= MAX_CAPTION_CHARS
    assert text.caption.endswith("word…")
    long_title = diagram_text(f"flowchart TD\n  accTitle: {'claim ' * 100}\n  A --> B\n").alt
    assert len(long_title) <= MAX_ALT_CHARS
    assert long_title.endswith("claim…")


# --- Derived from the source -----------------------------------------------------------------


def test_a_flowchart_is_read_along_its_edges_in_source_order() -> None:
    assert diagram_text(corpus_diagram()) == DiagramText(
        alt=(
            "Flowchart: User request → Agent runtime → Policy gateway (tool call + intent) → "
            "Workload identity (token exchange) → Policy gateway (scoped, 5-minute token) → "
            "Tool API (allowed); Policy gateway → Audit log (denied); "
            "Tool API → Policy gateway → Agent runtime"
        ),
        caption="",
    )


@pytest.mark.parametrize(
    ("source", "alt"),
    [
        ("flowchart LR\n  A --> B\n", "Flowchart: A → B"),
        ("graph TD; A-->B; B-->C", "Flowchart: A → B → C"),
        (
            "flowchart TD\n  A[Agent] --> B[Gateway]\n  B --> C[Tool]\n",
            "Flowchart: Agent → Gateway → Tool",
        ),
        (
            "flowchart TD\n  A --> B\n  B --> C\n  B --> D\n",
            "Flowchart: A → B → C; B → D",
        ),
        (
            "flowchart TD\n  A & B --> C\n  D -.-> E\n  F === G\n  H <--> I\n  J ~~~ K\n"
            "  L -- yes --> M\n  N -. maybe .-> O\n  P == sure ==> Q\n  R --o S\n  T x--x U\n",
            "Flowchart: A → C; B → C; D → E; F — G; H ↔ I; L → M (yes); N → O (maybe); "
            "P → Q (sure); R → S; T ↔ U; J; K",
        ),
        (
            'flowchart TD\n  A["Quoted (parens) label"] --> B(("Circle #35;1"))\n'
            "  B --> C[/Slanted/] --> D[\\Back\\] --> E>Flag] --> F{{Hex}}\n"
            '  F --> G[("Database")] --> H@{ shape: rounded, label: "Shaped node" }\n'
            '  H --> I["`**Bold** text`"] --> J[Line one<br/>line two] --> K(Round):::hot\n',
            "Flowchart: Quoted (parens) label → Circle #1 → Slanted → Back → Flag → Hex → "
            "Database → Shaped node → Bold text → Line one line two → Round",
        ),
        (
            "---\ntitle: Ignored\nconfig:\n  theme: dark\n---\n%%{init: {}}%%\n%% a comment\n"
            "flowchart LR\n  api-gw --> db.main\n  api-gw -->|reads| cache\n"
            "  subgraph Edge [Edge tier]\n    direction LR\n    cdn --> api-gw\n  end\n"
            "  classDef hot fill:#f96\n  class cdn hot\n  style db.main stroke:#333\n"
            '  linkStyle 0 stroke:#f00\n  click cdn href "https://example.com"\n',
            "Flowchart: api-gw → db.main; api-gw → cache (reads); cdn → api-gw",
        ),
        (  # a later label wins, as in Mermaid
            "flowchart TD\n  A[First] --> A2[Second]\n  A[Renamed] --> C\n",
            "Flowchart: Renamed → Second; Renamed → C",
        ),
        ("flowchart TD\n  Lonely[Just one box]\n", "Flowchart: Just one box"),
        ("flowchart TD\n", "Flowchart"),
    ],
)
def test_flowchart_alt_text(source: str, alt: str) -> None:
    assert diagram_text(source) == DiagramText(alt=alt, caption="")


@pytest.mark.parametrize(
    ("source", "alt"),
    [
        (
            "flowchart LR\n  G{Gateway} -->|allowed| T[Tool]\n  G -->|denied| L[(Audit log)]\n",
            "Flowchart: Gateway → Tool (allowed); Gateway → Audit log (denied)",
        ),
        (  # an edge into a subgraph names its title, however it is written
            "flowchart LR\n  user --> edge\n  subgraph edge [Edge tier]\n    cdn --> api\n  end\n"
            '  api -- "reads, then writes" --> core\n  subgraph core["Core #amp; data"]\n'
            "    db\n  end\n  subgraph plain\n  end\n  api --> plain\n",
            "Flowchart: user → Edge tier; cdn → api → Core & data (reads, then writes); "
            "api → plain; db",
        ),
        (  # a node that has its own label keeps it
            "flowchart LR\n  A --> svc[Service]\n  subgraph svc [Cluster]\n  end\n",
            "Flowchart: A → Service",
        ),
    ],
)
def test_edges_say_their_labels_and_subgraphs_their_titles(source: str, alt: str) -> None:
    assert diagram_text(source).alt == alt


def test_mermaid_entities_read_as_mermaid_draws_them() -> None:
    source = (
        "flowchart LR\n  A[Tom #amp; Jerry] --> B[x #lt; y #gt; z]\n"
        '  B --> C["say #quot;hi#quot;"] --> D[#35;lt; is not #lt;, #nope; stays]\n'
    )
    assert diagram_text(source).alt == (
        'Flowchart: Tom & Jerry → x < y > z → say "hi" → #lt; is not <, #nope; stays'
    )
    # The author's words too; a raw "<" is what is left of markup and goes, a decoded one stays.
    titled = (
        "flowchart TD\n  accTitle: Tom #amp; Jerry #lt;3 <b>\n"
        "  accDescr: Cost #lt; value #amp; #quot;fast#quot; #35;1\n  A --> B\n"
    )
    assert diagram_text(titled) == DiagramText(
        alt="Tom & Jerry <3 b>", caption='Cost < value & "fast" #1'
    )


def test_quoted_labels_may_run_over_lines() -> None:
    quoted = 'flowchart TD\n  A["Line one\n  line two"] --> B[Next]\n  B --> C\n'
    assert diagram_text(quoted).alt == "Flowchart: Line one line two → Next → C"
    markdown = 'flowchart TD\n  A["`**Line** one\nline "two"`"] --> B[Next]; B --> C\n'
    assert diagram_text(markdown).alt == 'Flowchart: Line one line "two" → Next → C'
    # Elsewhere a string ends with its line: a message's quote does not swallow the next one.
    sequence = 'sequenceDiagram\n  A->>B: a 5" screen\n  B->>C: fine\n'
    assert diagram_text(sequence).alt == 'Sequence diagram: A → B (a 5" screen) → C (fine)'


def test_a_quoted_edge_text_may_hold_a_pipe_or_an_arrow() -> None:
    source = 'flowchart LR\n  A -->|"a|b"| B\n  B -- "c --> d" --> C\n  C -->|plain| D\n'
    assert diagram_text(source).alt == "Flowchart: A → B (a|b) → C (c --> d) → D (plain)"


def test_a_derived_alt_that_fits_is_never_cut() -> None:
    first = ("word " * 28).strip()
    second = "x" * (MAX_ALT_CHARS - len("Flowchart: ") - len(first) - len(" → "))
    exact = diagram_text(f"flowchart LR\n  A[{first}] --> B[{second}]\n").alt
    assert exact == f"Flowchart: {first} → {second}"
    assert len(exact) == MAX_ALT_CHARS
    over = diagram_text(f"flowchart LR\n  A[{first}] --> B[{second}x]\n").alt
    assert over == f"Flowchart: {first} …"


def test_a_sequence_diagram_is_read_along_its_messages() -> None:
    source = (
        "sequenceDiagram\n  autonumber\n  participant C as Client\n  participant G as Gateway\n"
        '  actor T as "Tool owner"\n  C->>G: request\n  G->>+T: call\n  T-->>-G: result\n'
        "  Note over C,G: x->y is not a message\n  loop Every->minute\n    G-->>C: answer\n"
        "  end\n  C<<->>G: keep-alive\n"
    )
    assert diagram_text(source).alt == (
        "Sequence diagram: Client → Gateway (request) → Tool owner (call) → Gateway (result) → "
        "Client (answer) ↔ Gateway (keep-alive)"
    )


def test_a_state_diagram_is_read_along_its_transitions() -> None:
    source = (
        "stateDiagram-v2\n  [*] --> Idle\n  Idle --> Running : start\n"
        '  state "Waiting for approval" as Wait\n  Running --> Wait\n  Wait --> [*]\n'
    )
    assert diagram_text(source).alt == (
        "State diagram: Start → Idle → Running (start) → Waiting for approval → End"
    )


@pytest.mark.parametrize(
    ("source", "alt"),
    [
        ('pie title Pets adopted\n  "Dogs" : 386\n', "Pie chart: Pets adopted"),
        ("gantt\n  title Release plan\n  dateFormat YYYY-MM-DD\n", "Gantt chart: Release plan"),
        ("classDiagram\n  Animal <|-- Duck\n", "Class diagram"),
        ("erDiagram\n  CUSTOMER ||--o{ ORDER : places\n", "Entity relationship diagram"),
        ("journey\n  title My working day\n", "User journey: My working day"),
        ("notADiagram\n  A --> B\n", DEFAULT_DIAGRAM_ALT),
        ("", DEFAULT_DIAGRAM_ALT),
        ("%% only a comment\n", DEFAULT_DIAGRAM_ALT),
    ],
)
def test_other_diagram_types_say_what_they_are(source: str, alt: str) -> None:
    assert diagram_text(source).alt == alt


def test_a_long_description_stops_after_the_last_step_that_fits() -> None:
    steps = "\n".join(
        f"  N{i}[Step {i} of the long pipeline] --> N{i + 1}[Step {i + 1} of the long pipeline]"
        for i in range(30)
    )
    alt = diagram_text(f"flowchart LR\n{steps}\n").alt
    assert len(alt) <= MAX_ALT_CHARS
    assert alt.startswith("Flowchart: Step 0 of the long pipeline → Step 1 of the long pipeline")
    assert alt.endswith("pipeline …")  # a whole step, never a dangling arrow
    huge = diagram_text(f"flowchart TD\n  A[{'enormous ' * 80}] --> B\n").alt
    assert len(huge) <= MAX_ALT_CHARS
    assert huge.startswith("Flowchart: enormous enormous")
    assert huge.endswith("enormous…")


def test_only_the_first_part_of_a_huge_source_is_read() -> None:
    padding = "%%" + "x" * MAX_SCAN_CHARS + "\n"
    assert diagram_text(f"flowchart TD\n  A --> B\n{padding}  accTitle: Too late\n").alt == (
        "Flowchart: A → B"
    )


def test_hostile_or_broken_sources_always_give_plain_text_within_the_limit() -> None:
    rng = random.Random(20261201)
    alphabet = [*'ABab01 \t\n[](){}<>|&;:"`#-=.~ox@*/\\%', "-->", "\u2028", "\x00", "é"]
    headers = ["flowchart TD\n", "graph LR;", "sequenceDiagram\n", "stateDiagram-v2\n", "pie ", ""]
    for _ in range(400):
        body = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 300)))
        source = rng.choice(headers) + body
        text = diagram_text(source)
        assert text == diagram_text(source)  # deterministic
        assert text.alt
        assert len(text.alt) <= MAX_ALT_CHARS
        assert len(text.caption) <= MAX_CAPTION_CHARS
        for value in (text.alt, text.caption):
            assert not NOT_PLAIN.search(value)
            assert value == value.strip()
            assert "  " not in value
