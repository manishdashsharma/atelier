---
name: unslop
description: Turn vibecoded, AI-looking UI into a designed interface with its own character - audit the tells (purple gradients, glows, gradient text, emoji labels, "New ✨" badges, glossy blobs, uppercase tracked labels, pulsing elements, uneven spacing, hype copy), set a direction from the product itself, then fix spacing, color, icons, copy, type, layout, details, visuals and motion in that order, in Tailwind. Use when the user says unslop, "looks AI-generated", "looks like every other SaaS", "make this look designed", or asks to polish or redesign a screen.
license: CC-BY-4.0
---

# Unslop

Adapted from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir), heydamir.design/unslop), licensed CC BY 4.0. Keep this credit in any copy or adaptation.

Vibecoded UI fails in predictable ways: every surface glows, every label has an emoji, spacing is whatever the model typed that day, the copy shouts. Unslopping fixes the craft and keeps the product — features, content and section order stay; every size, color, word and image becomes deliberate.

The difference between slop and craft is where the richness goes. Slop spreads color and effects over the chrome. Craft keeps the chrome quiet and puts the richness into one or two moments people remember: a rendered object, a chart drawn with care, a character, an image from the product's world.

## Run it

1. **Look.** Find the files that render the screen. Run it and screenshot it so you judge what people see. Only a URL? Save the page and work on a copy. Only a screenshot? Rebuild it as one static HTML file (Tailwind Play CDN) first and treat that as the original.
2. **Audit.** List every tell below with where it lives, one line each.
3. **Decide how much to change.**
   - Heavy slop → full process.
   - Light slop → polish mode: fix only what the audit found; keep palette, type, layout; bigger ideas go in the report as suggestions.
   - No slop → say so, suggest two or three refinements with exact values, apply only if asked. Never change a good screen just to make it different.
4. **Set the direction and stop.** Five lines (Product, Character, World, Moments, Signature — see `design-direction`). Show audit + direction, wait for an answer unless told to just do it.
5. **Fix in nine passes, in order**, each across the whole screen before the next.
6. **Check** with the checklist, re-render (at most three renders per run), compare with the audit.
7. **Report** the direction and a few lines per pass.

## The tells

Color: violet→blue gradients, gradient text, colored glows and shadows, radial color washes, blobs/orbs behind content, neon borders, ten slightly different lavenders. Type: 700–900 headings, uppercase tracked labels (`NAVIGATION`), italic emphasis, negative tracking on small text, mixed number formats. Icons: emoji as icons or in labels, mixed icon sets and strokes, colored icons. Copy: "Welcome back, Sam! 👋", exclamation marks, "Search anything…", hype words, unverifiable claims, `[X]` / `123,456` mock data, `New ✨` / `Beta 🚀` / `PRO` badges. Layout: everything centered and stacked, identical equal cards, app squeezed into a narrow column, multiple primary buttons. Details: one radius on everything or pills everywhere, glowing count pills, rainbow bars in one series, sparkline in every stat card, sparkle-tile logo. Motion: `animate-pulse`/`animate-ping` on things that aren't live, shimmer on headings, floating elements, `hover:scale` on cards, `transition-all`, every section flying in. Spacing: `mt-[13px]`-style values, uneven gaps, misaligned columns.

## The nine passes

**1. Spacing.** 4px grid; same thing, same size; space shows grouping (inside < between); things line up in columns; padding follows density (compact 16, cards 20–24, page 24–32); nav rows 32–36 with 2–4 gaps; remove one-off values. Details in `layout-spacing`.

**2. Color.** One neutral ramp tinted toward the world; in apps, surfaces stay near-neutral and content carries the color. Three text roles. One accent in the chrome, used rarely. Moments may be rich. A real brand color becomes the accent. Accent with text on it reaches 4.5:1. Remove hue gradients, gradient text, glows, colored shadows, washes, blobs, neon borders. Hairline borders at 6–10% of the text color. Dark themes: depth from surface steps, not shadows. Details in `color-system`.

**3. Icons.** Emoji → line icons from one set (the project's, else lucide). One size and stroke (16 or 18, 1.5). Icons take their text role's color. Fixed icon box and gap. Drop icons that add nothing; categories needing color get a small dot.

**4. Copy.** Headlines say what it does for whom. No exclamation marks, no greeting headlines, short labels, changes say what they compare to (`+12% vs last month`), no trailing periods on short strings, no hype, unverifiable claims confirmed or removed, realistic mock data, badges gone or quiet text. Details in `ux-writing`.

**5. Type.** Chosen for the character; one family plus at most one partner. A few sizes, weights 400 and 500 (600 rarely). Hierarchy from size and color. Sentence case. No negative tracking on small text. `tabular-nums`, one number format. No italic emphasis. Details in `typography`.

**6. Layout.** Keep sections and order. Apps keep real app proportions (sidebar 240–280, fluid content to ~1440–1600). The strongest landing hero is a scene: one image edge to edge, subject on one side, headline on its calm space, product view rising from the bottom. Without one, an asymmetric split. One primary + at most one secondary action. Quiet nav. First screen composed as a whole with no dead band. Mobile stacks in reading order.

**7. Details.** Nested radii add up (controls 8–10, cards 12–16, panels 14–20). Counts and meta as quiet muted text. Shortcuts as keycaps. Charts on a muted grid, one accent per chart, one main chart clearly biggest, type matched to data (trend → line, comparison → bars, share → one stacked bar). Stat cards are numbers: label, figure, change with comparison — no decoration. Vary card sizes. Active state = small surface step + hairline. The signature detail where it belongs, nowhere else.

**8. Visuals.** Decorative filler goes (orbs, nebulas, floating cubes, glowing grids, holographic brains). A landing hero gets a visual that shows something true: a scene from the world (image tool if available, with empty space for the headline) or the product itself built in code with plausible data, carrying a moment. Dashboards almost never need generated images; their moments come from the product. No image tool → build what you can in code, write prompts for the rest, leave correctly sized slots.

**9. Motion.** Remove pointless loops, `transition-all`, bouncy springs, hover scale, big hover moves. Keep motion that explains: quick color hover, tiny press scale, menu fades and rises from its origin, numbers tween. Name transitioned properties. One curve, a few durations. At most one entrance on load. Details in `motion-web`.

## Do not

Rename the product. Change what it is or invent features, claims or data. Replace removed decoration with new decoration, or swap one trend for another (glass, grain, noise, neon, bento). Fall back to the same look for every product.

## Checklist

- [ ] Direction written; every pass follows it
- [ ] Spacing on the 4px scale; equal things equal; icons, labels, numbers in aligned columns
- [ ] One tinted neutral ramp, three text roles, one accent with enough contrast
- [ ] No hue gradients, gradient text, glows, colored shadows, blobs; no emoji in the interface
- [ ] One icon set, one size and stroke
- [ ] Weights 400–600, no uppercase tracked labels, no italic, no negative tracking on small text
- [ ] No exclamation marks, no greeting headline, no unverified claims, one number format with tabular figures
- [ ] Nested radii add up; buttons share the control radius
- [ ] Hero has a real visual or a product preview with a moment
- [ ] No looping or bouncy motion, one easing curve, no animated layout properties
- [ ] Template check: swap the name for a competitor's — if it still fits, push direction, copy, visual and signature harder
