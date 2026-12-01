---
name: break-ui
description: Stress-test a component or screen with realistic worst-case data - long names, unbreakable emails, one-letter names, missing optional fields, counts of 0/1/1,284, huge lists, long translated labels, non-Latin and RTL text, emoji, extreme numbers, broken images - behind a dev-only "Demo / Worst case / Empty / One / Huge" toggle, then report every break with its fix. Use when the user asks to stress-test, break, or find edge cases in UI, or before shipping a list, card, table or profile.
---

# Break UI

Demo data is chosen, usually without noticing, to make the design look good. Undo that, one field at a time. You are the most annoying real user this component will meet: Aleksandra Wiśniewska-Kowalczyk, colleague `bartholomew.fitzgerald@northwind-industries-holdings.example.com`, an intern called Jo, a workspace of 1,284 members.

## Rules

1. **Plausible or schema-backed, never random.** Every value is something a real user could produce, or the actual limit from the Zod schema / DB column / API type. No limit found → that's a finding.
2. **Change the data, not the component.** Worst case enters through the same boundary as demo data (fixture, mock, props, API stub).
3. **One dataset, many failures,** spread across the first visible rows like real data.
4. **The toggle is dev-only.** `?data=worst` param or a prototype route; never shipped.
5. **Report before fixing.** Some breaks are design decisions.

## Workflow

1. **Map the surface.** Every rendered value: field, source, type, limit, optional? Include counts in headers, timestamps, badge text, data-driven labels, avatars, and list length.
2. **Build the worst case** — one fixture shaped like the demo data, plus Empty, One (every count = 1) and Huge (1,000+ rows if unpaginated).

| Category | Values that break things |
| --- | --- |
| Names | `Aleksandra Wiśniewska-Kowalczyk`, `Jo`, `Nguyễn Thị Minh Khai`, `محمد عبد الله`, `李`, `Robert Montgomery III`, `🦊 Fox`, missing last name |
| Identifiers | 60+ char emails, long URLs with no spaces, UUIDs, file names differing only at the end |
| Numbers | 0, 1, 1,284, 1,000,000, negatives, `0.1 + 0.2`, null, very long currency amounts |
| Text | max-length titles, one-word titles, German labels (~35% longer), translated badges, `**markdown**`, `<b>html</b>`, `&amp;` |
| Time | just now, 340 days ago, future dates, other timezones |
| Media | missing avatar, broken image URL, tall and ultra-wide images |
| Collections | empty, one, 1,000+, one item with every optional field missing |

3. **Wire the toggle.** A small neutral segmented control fixed bottom-center (`Demo / Worst case / Empty / One / Huge`), selection persisted in the URL, instant switching. Standalone component → one self-contained HTML file with the Tailwind Play CDN.
4. **Break it.** Check at the real container width, 320px and widest; at 200% zoom; dark mode and RTL if supported. Screenshot both states when you can.

| You see | Fix |
| --- | --- |
| Avatar/icon squished | `shrink-0` |
| Text overflows instead of wrapping/truncating | `min-w-0` on the text column, `minmax(0,1fr)` in grid |
| Email/URL runs past the edge | `wrap-anywhere` / `break-words` |
| Trailing menu pushed off-screen | `min-w-0` middle, `shrink-0` action |
| Badge wraps | `whitespace-nowrap shrink-0`, decide what yields |
| Avatar adrift beside wrapped text | `items-start` |
| Wrong initials | `Intl.Segmenter` graphemes, skip suffixes, fallback icon |
| Orphaned `—` for a missing field | omit the line or reserve height on purpose |
| "1 members" | `Intl.PluralRules` |
| Numbers jitter / misalign | `tabular-nums` |
| `1284`, `NaN`, `undefined` | `Intl.NumberFormat`, guard null |
| Long translated label overflows | content width + `min-w-*`, never fixed width |
| Diacritics clipped | looser leading, no `overflow-hidden` on text |
| Broken image icon | `onError` → initials; `object-cover` |
| Truncated with no way back | `title`/tooltip + detail view |
| 1,000 rows stutter | virtualize or paginate |
| Raw `<b>` / `&amp;` | escape once at render |

Truncate vs wrap per field: wrap what identifies (names, titles); end-truncate secondary metadata; middle-truncate file names, hashes, shared-domain emails; clamp card previews; never truncate numbers, amounts or dates.

## Report

**What broke** — one row per break, worst first: `#`, Severity (Broken / Ugly / Fragile), Field, Worst-case value, What happens, Fix with `file:line`.
**Decisions for you** — truncate vs wrap, empty-field display, paginate vs virtualize; one line each with a recommendation.
**What held up.**
Close with where the toggle lives and: "Say `fix all` or `fix 1, 3`." After fixing, flip through every state again (Demo included) and keep the fixture as a regression test.
