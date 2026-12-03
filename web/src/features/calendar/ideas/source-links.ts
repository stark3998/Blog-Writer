/**
 * An idea's source links as the owner types them: one link per line, up to 10 in all with the
 * idea's own link (`Idea.url`). The article's research reads them first, as links the owner typed
 * (`ownerUrls`). The server checks them again (https, repeats, the total, the blocklist). Pure, so
 * it is tested in Node.
 */

/** An idea's links in all: its link plus its sources (`MAX_IDEA_SOURCES` on the server). */
export const MAX_IDEA_LINKS = 10;

/** The lines of the field, trimmed, without blanks. */
export function sourceLines(text: string): string[] {
  return text
    .split('\n')
    .map((line) => line.trim())
    .filter((line) => line !== '');
}

function isHttpsLink(value: string): boolean {
  let url: URL;
  try {
    url = new URL(value);
  } catch {
    return false;
  }
  return url.protocol === 'https:' && url.hostname.includes('.') && !/\s/.test(value);
}

/** The links to send: in order, without repeats and without the idea's own link. */
export function cleanSourceUrls(text: string, link: string | null): string[] {
  const own = link?.trim() ?? '';
  return [...new Set(sourceLines(text))].filter((line) => line !== own);
}

/**
 * Why the field cannot be saved, or `undefined`: a line that is not an https:// link, or more than
 * 10 links counting the idea's own link.
 */
export function sourceUrlsProblem(text: string, link: string | null): string | undefined {
  const lines = sourceLines(text);
  const bad = lines.findIndex((line) => !isHttpsLink(line));
  if (bad !== -1) return `Line ${String(bad + 1)} isn’t a whole https:// link.`;
  const own = link?.trim() ? 1 : 0;
  if (own + cleanSourceUrls(text, link).length > MAX_IDEA_LINKS) {
    return own
      ? `Up to ${String(MAX_IDEA_LINKS)} links in all, counting the idea’s link.`
      : `Up to ${String(MAX_IDEA_LINKS)} links.`;
  }
  return undefined;
}
