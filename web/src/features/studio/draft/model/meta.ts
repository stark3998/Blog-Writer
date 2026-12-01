import { FRONTMATTER_LIMITS, SLUG_PATTERN } from '@/features/editor';

import type { ArticleMeta, ArticleMetaIn } from './types';

/**
 * The article details (frontmatter, dialect section 2) as the owner edits them: strings in form
 * fields, checked here with the dialect's rules so a bad value never stops the text from saving.
 * A field that does not pass keeps its last saved value in the save until it is fixed.
 *
 * The search title and description (`seoTitle`, `seoDescription`) ride along: what search results
 * show instead of the title and the excerpt. They are not in the frontmatter and not in the
 * content hash (editing them never makes the gates stale); plain text with hard limits here, and
 * the lint warns outside the lengths that read best (`SEO_TITLE_TARGET`, `SEO_DESCRIPTION_RANGE`).
 */

export interface SeriesDraft {
  readonly id: string;
  readonly title: string;
  readonly part: string;
  readonly total: string;
}

export interface MetaDraft {
  readonly title: string;
  readonly slug: string;
  readonly excerpt: string;
  readonly pillar: string;
  readonly format: string;
  /** Comma-separated, as typed. */
  readonly tags: string;
  /** `null` when the article is not part of a series. */
  readonly series: SeriesDraft | null;
  /** The search result title (`''`: none, search results show the title). */
  readonly seoTitle: string;
  /** The search result snippet (`''`: none, search results show the excerpt). */
  readonly seoDescription: string;
}

export type MetaField =
  | 'title'
  | 'slug'
  | 'excerpt'
  | 'pillar'
  | 'format'
  | 'tags'
  | 'series.id'
  | 'series.title'
  | 'series.part'
  | 'series.total'
  | 'seoTitle'
  | 'seoDescription';

export type MetaErrors = Partial<Record<MetaField, string>>;

/** Pillar and format ids are short slugs on the server (`_ShortSlug`, 40 characters). */
const SHORT_SLUG_MAX = 40;
const SERIES_PART_MAX = 9999;

/** The server's hard limits on the search fields (`MAX_SEO_TITLE`, `MAX_SEO_DESCRIPTION`). */
export const SEO_TITLE_MAX = 70;
export const SEO_DESCRIPTION_MAX = 170;
/** The lengths that read best in search results (the lint warns outside them). */
export const SEO_TITLE_TARGET = 60;
export const SEO_DESCRIPTION_RANGE: readonly [number, number] = [120, 160];

/** Characters as the server counts them: code points, not UTF-16 units. */
export function charCount(value: string): number {
  return Array.from(value).length;
}

export const EMPTY_META_DRAFT: MetaDraft = {
  title: '',
  slug: '',
  excerpt: '',
  pillar: '',
  format: '',
  tags: '',
  series: null,
  seoTitle: '',
  seoDescription: '',
};

export function draftFromMeta(meta: ArticleMeta | undefined): MetaDraft {
  if (!meta) return EMPTY_META_DRAFT;
  const series = meta.series ?? null;
  return {
    title: meta.title ?? '',
    slug: meta.slug ?? '',
    excerpt: meta.excerpt ?? '',
    pillar: meta.pillar ?? '',
    format: meta.format ?? '',
    tags: (meta.tags ?? []).join(', '),
    series: series
      ? {
          id: series.id,
          title: series.title,
          part: String(series.part),
          total: series.total === null || series.total === undefined ? '' : String(series.total),
        }
      : null,
    seoTitle: meta.seoTitle ?? '',
    seoDescription: meta.seoDescription ?? '',
  };
}

/** The tags typed as a list: split on commas, trimmed, empty entries dropped. */
export function parseTags(value: string): string[] {
  return value
    .split(',')
    .map((tag) => tag.trim())
    .filter((tag) => tag !== '');
}

// eslint-disable-next-line no-control-regex -- the dialect forbids control characters in plain-text fields.
const CONTROL_OR_BREAK = /[\u0000-\u001f\u007f-\u009f\u2028\u2029]/;

/**
 * What else the server refuses in the search fields (`domain.articles.is_plain_line`, which the
 * published `seo` takes as is): a byte-order mark, the non-characters U+FFFE and U+FFFF, and a lone
 * surrogate (a broken emoji). With the `u` flag a whole surrogate pair, an emoji, is one code point
 * outside the range.
 */
const HIDDEN_CHARACTER = /[\u{FEFF}\u{FFFE}\u{FFFF}\u{D800}-\u{DFFF}]/u;

/** A search field's error: plain text on one line (`plainTextError`) without hidden characters. */
function searchTextError(value: string, max: number): string | undefined {
  const error = plainTextError(value, max, charCount);
  if (error !== undefined || !HIDDEN_CHARACTER.test(value)) return error;
  return 'Remove the hidden character (a byte-order mark or a broken emoji): retype the text around it.';
}

function plainTextError(value: string, max: number, length: (text: string) => number = (text) => text.length): string | undefined {
  if (value === '') return undefined;
  if (value !== value.trim()) return 'Remove the spaces at the start or end.';
  if (value.includes('<')) return 'Plain text only: remove the “<”.';
  if (CONTROL_OR_BREAK.test(value)) return 'Keep it on one line.';
  if (length(value) > max) return `Use at most ${max} characters.`;
  return undefined;
}

function slugError(value: string, max: number): string | undefined {
  if (value === '') return undefined;
  if (!SLUG_PATTERN.test(value)) return 'Use lowercase letters, digits and single hyphens, like agent-identity.';
  if (value.length > max) return `Use at most ${max} characters.`;
  return undefined;
}

function partError(value: string, required: boolean): string | undefined {
  if (value.trim() === '') return required ? 'Give the part number.' : undefined;
  if (!/^\d+$/.test(value.trim())) return 'Use a whole number.';
  const number = Number(value.trim());
  if (number < 1 || number > SERIES_PART_MAX) return `Use a number from 1 to ${SERIES_PART_MAX}.`;
  return undefined;
}

/** Field errors, by the dialect's rules. Empty fields are fine while drafting. */
export function validateMetaDraft(draft: MetaDraft): MetaErrors {
  const errors: MetaErrors = {};
  const set = (field: MetaField, message: string | undefined) => {
    if (message) errors[field] = message;
  };
  set('title', plainTextError(draft.title, FRONTMATTER_LIMITS.title));
  set('excerpt', plainTextError(draft.excerpt, FRONTMATTER_LIMITS.excerpt));
  set('slug', slugError(draft.slug, FRONTMATTER_LIMITS.slug));
  set('pillar', slugError(draft.pillar, SHORT_SLUG_MAX));
  set('format', slugError(draft.format, SHORT_SLUG_MAX));
  set('seoTitle', searchTextError(draft.seoTitle, SEO_TITLE_MAX));
  set('seoDescription', searchTextError(draft.seoDescription, SEO_DESCRIPTION_MAX));

  const tags = parseTags(draft.tags);
  if (tags.length > FRONTMATTER_LIMITS.tags) {
    set('tags', `Use at most ${FRONTMATTER_LIMITS.tags} tags.`);
  } else {
    const bad = tags.find((tag) => slugError(tag, Math.min(FRONTMATTER_LIMITS.tag, SHORT_SLUG_MAX)) !== undefined);
    const duplicate = tags.find((tag, index) => tags.indexOf(tag) !== index);
    if (bad !== undefined) set('tags', `“${bad}” isn’t a tag: use lowercase letters, digits and hyphens, at most ${FRONTMATTER_LIMITS.tag} characters.`);
    else if (duplicate !== undefined) set('tags', `“${duplicate}” is listed twice.`);
  }

  if (draft.series) {
    const { id, title, part, total } = draft.series;
    set('series.id', id === '' ? 'Give the series an id.' : slugError(id, FRONTMATTER_LIMITS.slug));
    set('series.title', title === '' ? 'Give the series a title.' : plainTextError(title, FRONTMATTER_LIMITS.seriesTitle));
    set('series.part', partError(part, true));
    const totalError = partError(total, false);
    if (totalError) set('series.total', totalError);
    else if (total.trim() !== '' && part.trim() !== '' && Number(total) < Number(part)) {
      set('series.total', 'The total can’t be lower than the part.');
    }
  }
  return errors;
}

function seriesErrors(errors: MetaErrors): boolean {
  return Boolean(errors['series.id'] ?? errors['series.title'] ?? errors['series.part'] ?? errors['series.total']);
}

/**
 * The details to save: every valid field as typed, every invalid one as it was last saved, so
 * the text keeps saving while a detail is being fixed.
 */
export function metaForSave(draft: MetaDraft, errors: MetaErrors, saved: ArticleMeta | undefined): ArticleMetaIn {
  const text = (field: 'title' | 'excerpt' | 'slug' | 'pillar' | 'format' | 'seoTitle' | 'seoDescription'): string | null => {
    if (errors[field]) return saved?.[field] ?? null;
    const value = draft[field];
    return value === '' ? null : value;
  };
  const tags = errors.tags ? [...(saved?.tags ?? [])] : parseTags(draft.tags);
  let series: ArticleMetaIn['series'] = null;
  if (draft.series && !seriesErrors(errors)) {
    const { id, title, part, total } = draft.series;
    series = { id, title, part: Number(part), total: total.trim() === '' ? null : Number(total) };
  } else if (draft.series) {
    const previous = saved?.series ?? null;
    series = previous ? { id: previous.id, title: previous.title, part: previous.part, total: previous.total ?? null } : null;
  }
  return {
    title: text('title'),
    slug: text('slug'),
    excerpt: text('excerpt'),
    pillar: text('pillar'),
    format: text('format'),
    tags,
    series,
    seoTitle: text('seoTitle'),
    seoDescription: text('seoDescription'),
  };
}

/** A stable string for comparing two sets of details. */
export function metaKey(meta: ArticleMetaIn): string {
  return JSON.stringify([
    meta.title ?? null,
    meta.slug ?? null,
    meta.excerpt ?? null,
    meta.pillar ?? null,
    meta.format ?? null,
    meta.tags ?? [],
    meta.series ? [meta.series.id, meta.series.title, meta.series.part, meta.series.total ?? null] : null,
    meta.seoTitle ?? null,
    meta.seoDescription ?? null,
  ]);
}

/** The details a published article needs (`ArticleMeta.missing_for_publish`), by label. */
export const REQUIRED_FOR_PUBLISH: readonly { readonly field: 'title' | 'slug' | 'excerpt' | 'pillar' | 'format'; readonly label: string }[] = [
  { field: 'title', label: 'Title' },
  { field: 'slug', label: 'Slug' },
  { field: 'excerpt', label: 'Excerpt' },
  { field: 'pillar', label: 'Pillar' },
  { field: 'format', label: 'Format' },
];

export function missingForPublish(meta: ArticleMeta | undefined): string[] {
  return REQUIRED_FOR_PUBLISH.filter(({ field }) => !meta?.[field]).map(({ label }) => label);
}

/** A slug from a title: lowercase ASCII words joined by hyphens, cut at a word boundary. */
export function slugify(title: string, max: number = FRONTMATTER_LIMITS.slug): string {
  const words = title
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, ' ')
    .trim()
    .split(/\s+/)
    .filter(Boolean);
  let slug = '';
  for (const word of words) {
    const next = slug === '' ? word : `${slug}-${word}`;
    if (next.length > max) break;
    slug = next;
  }
  return slug === '' ? (words[0]?.slice(0, max) ?? '') : slug;
}
