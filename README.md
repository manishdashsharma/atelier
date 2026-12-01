# UI/UX Skills for Claude Code

Opinionated skills that teach Claude Code to design and build interfaces the same way every time: Tailwind-first, grounded in the product, polished down to the easing curve, accessible, and verified on screen. Web (Next.js, Vite, shadcn/ui), mobile (Expo, React Native, NativeWind, Reanimated) and code-rendered visuals (three.js, posters, films).

Say **"build an iOS focus-timer app with Expo"** and Claude scopes the screens, proposes a direction from the product's own world, waits for your OK, sets up Tailwind (asking first if it's missing), wires tokens into `DESIGN.md`, builds every screen with every state, adds motion only where it earns its place, reviews itself, and checks the result in the iOS simulator.

## Install

```
/plugin marketplace add manishdashsharma/ui-ux-skills
/plugin install ui-ux@ui-ux-skills
```

Skills trigger from what you ask, or call them directly, for example `/ui-ux:create-ui`.

## Skills

| Skill | What it does |
| --- | --- |
| `ui-conventions` | House rules: Tailwind-first (asks before installing if missing), `DESIGN.md` as source of truth, semantic tokens, library picks, quality floor, verification. |
| `tailwind-setup` | Installs Tailwind v4 (web) or NativeWind (Expo) and wires the token layer: colors, type, radius, shadows, easing. |
| `create-ui` | Builds a whole app or page set from a brief: scope → direction → foundation → screens → motion → review → verify. |
| `design-direction` | Grounds the look in the subject, writes a five-line direction, plans tokens, checks against AI defaults, locks `DESIGN.md`. Includes 10 theme presets. |
| `color-system` | OKLCH ramps, semantic tokens, dark mode, one meaning per color, measured contrast. |
| `typography` | Faces, role-based scale, line-height and tracking by size, wrapping, numbers, punctuation. |
| `layout-spacing` | 4px rhythm, grouping, alignment, hierarchy, responsive structure, safe areas, RTL, overflow traps. |
| `ui-polish` | Press states, nested radii, shadows vs borders, icons, popover origin, tooltips, the fixes cheatsheet. |
| `motion-web` | Frequency gate, cheapest tool, strong easing tokens, exact durations, choreography, celebrations, performance. |
| `motion-native` | Reanimated 4 + Gesture Handler on the UI thread, springs, sheets, haptics, Rive characters, success screens. |
| `apple-design` | Fluid interfaces: interruptibility, springs, velocity handoff, momentum, rubber-banding, materials, the eight principles. |
| `mobile-web` | Makes web apps feel native on phones: hover, tap flash, `dvh`, input zoom, safe areas, overscroll. |
| `accessibility` | WCAG 2.2 AA: native first, keyboard, focus, targets, forms, names, contrast, motion, zoom. |
| `ux-writing` | Buttons, errors, empty states, confirmations, success copy, strings in code. |
| `shadcn-ui` | CLI, composition rules, and theming shadcn to your direction instead of shipping its default look. |
| `unslop` | Audits the AI tells and fixes spacing → color → icons → copy → type → layout → details → visuals → motion. |
| `ui-review` | Evidence-based ranked review with Before/After/Why, escalation triggers and a verdict. |
| `break-ui` | Worst-case data behind a dev toggle; reports every break with its fix. |
| `reference-match` | The Cook Loop: match reference images/videos over long runs with critics, ledgers and gated final renders. |
| `canvas-design` | Posters and static art from a written design philosophy. |
| `ux-strategy` | Briefs, JTBD, flows, IA, forms, onboarding, states, laws of UX, heuristic evaluation, test plans. |
| `learn-taste` | Turns your corrections into rules in `DESIGN.md` (user-invoked). |

## The opinions

These skills are deliberately strict. Disagree with one? Put your rule in the project's `CLAUDE.md` or `DESIGN.md` — project rules always win.

- Tailwind for all styling. If it's missing, Claude asks to install it rather than writing plain CSS.
- One `DESIGN.md` per project holds the direction, tokens and learned rules; every screen reuses it.
- Components use semantic tokens only — no raw hex, no `bg-blue-600`.
- The direction comes from the product's world, never from what's trending. The usual AI looks are treated as defaults, not choices.
- Chrome stays quiet; richness goes into one or two moments.
- Animate only what earns it: never keyboard actions, never `ease-in`, never `scale(0)`, never `transition-all`. Springs for anything a finger touches.
- Every screen has loading, empty, error and success states, works at 320px and 200% zoom, and respects reduced motion.
- Nothing is called done until it was looked at — browser screenshot or iOS simulator — and device-only checks are named as pending.
- No code comments, no abstractions or features nobody asked for.

## What you can ask

- "Build a Pomodoro iOS app in Expo where dogs walk while the timer runs; use my design system and Mobbin for success-screen ideas." → `create-ui` with `design-direction`, `motion-native` (Rive placeholders until your characters are ready), `apple-design`, verified in the simulator.
- "Make this dashboard stop looking AI-generated." → `unslop`.
- "Review the checkout flow." → `ui-review`.
- "Build a three.js world that matches these 9 references, zero external assets, stills first, 4K video after I approve." → `reference-match`.
- "Design a poster for our launch." → `canvas-design`.

## Layout

```
.claude-plugin/
  plugin.json
  marketplace.json
skills/
  <skill>/SKILL.md
  design-direction/references/themes.md
  reference-match/scripts/side-by-side.mjs   reference | render comparison sheets (ffmpeg)
  reference-match/scripts/color_check.py     per-region saturation/brightness delta
```

## Credits

Built on the work of Emil Kowalski, Jakub Krehel, Damir Sokolovsky (unslop, CC BY 4.0), Leonxlnx (cook), codeswithroh (tastemaker), Anthropic (frontend-design, theme-factory, canvas-design), shadcn, and Owl-Listener (designer-skills). See [CREDITS.md](CREDITS.md).

## Built by

**Manish Dash Sharma**, Senior Software Engineer, GenAI & Full-Stack Developer.

🌐 [manishdashsharma.com](https://www.manishdashsharma.com/) · 🐙 [@manishdashsharma](https://github.com/manishdashsharma)
