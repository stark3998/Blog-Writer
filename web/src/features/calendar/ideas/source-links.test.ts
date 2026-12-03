import { describe, expect, it } from 'vitest';

import { cleanSourceUrls, MAX_IDEA_LINKS, sourceLines, sourceUrlsProblem } from './source-links';

const LINK = 'https://techcommunity.microsoft.com/blog/security/mcp-safety/4543969';
const REPO = 'https://github.com/microsoft/agent-governance-toolkit';

describe('an idea’s source links', () => {
  it('reads one link per line, trimmed, without blanks', () => {
    expect(sourceLines(`  ${REPO}  \n\n${LINK}\n   \n`)).toEqual([REPO, LINK]);
    expect(sourceLines('')).toEqual([]);
  });

  it('sends each link once and never the idea’s own link again', () => {
    expect(cleanSourceUrls(`${REPO}\n${LINK}\n${REPO}`, LINK)).toEqual([REPO]);
    expect(cleanSourceUrls(`${REPO}\n${LINK}`, null)).toEqual([REPO, LINK]);
    expect(cleanSourceUrls('', LINK)).toEqual([]);
  });

  it('takes only whole https links', () => {
    expect(sourceUrlsProblem(`${REPO}\n${LINK}`, null)).toBeUndefined();
    expect(sourceUrlsProblem(`${REPO}\nhttp://example.com/plain`, null)).toBe('Line 2 isn’t a whole https:// link.');
    expect(sourceUrlsProblem('github.com/microsoft', null)).toBe('Line 1 isn’t a whole https:// link.');
    expect(sourceUrlsProblem('https://localhost/x', null)).toBe('Line 1 isn’t a whole https:// link.');
    expect(sourceUrlsProblem('', LINK)).toBeUndefined();
  });

  it('counts the idea’s own link toward the ten', () => {
    const ten = Array.from({ length: MAX_IDEA_LINKS }, (_, index) => `https://docs.example.org/${String(index)}`);
    expect(sourceUrlsProblem(ten.join('\n'), null)).toBeUndefined();
    expect(sourceUrlsProblem(ten.join('\n'), LINK)).toBe('Up to 10 links in all, counting the idea’s link.');
    expect(sourceUrlsProblem([...ten, 'https://docs.example.org/10'].join('\n'), null)).toBe('Up to 10 links.');
    // Repeats and the idea's own link do not count twice.
    expect(sourceUrlsProblem([...ten.slice(0, 9), ten[0] ?? '', LINK].join('\n'), LINK)).toBeUndefined();
  });
});
