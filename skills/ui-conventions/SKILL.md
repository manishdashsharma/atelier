---
name: ui-conventions
description: The house rules for every UI task — Tailwind-first styling (and what to do when Tailwind is missing), DESIGN.md as the source of truth, semantic tokens, component and library choices, the quality floor, and how to verify. Use whenever writing, editing, styling or reviewing any frontend code (React, Next.js, Vite, Expo/React Native, HTML, three.js overlays), even for a one-line className change.
---

# UI Conventions

Apply these to every UI file you touch. A project's own `CLAUDE.md` or `DESIGN.md` overrides anything here; otherwise match the surrounding code first and these rules second. Every other skill in this plugin assumes these rules.

## 1. Tailwind first, always

All styling is Tailwind utility classes. No CSS Modules, no styled-components, no inline `style={{}}` for static values, no new `.css` files with hand-written component classes.

**Before writing the first line of UI, detect Tailwind:**

| Stack | Tailwind is present when |
| --- | --- |
| Web (Next.js, Vite, Astro, Remix) | `tailwindcss` in `package.json` **and** `@import "tailwindcss"` (v4) or `@tailwind base` (v3) in the global CSS |
| Expo / React Native | `nativewind` + `tailwindcss` in `package.json`, `global.css` imported in the root layout, `className` works on a `View` |
| Plain HTML prototype | Tailwind Play CDN script in `<head>` (prototypes only, never production) |

**If Tailwind is not installed, stop and ask before writing UI.** Use the question tool if you have one (otherwise ask in plain text and stop):

> This project doesn't have Tailwind yet. These UI skills are Tailwind-first. Install it now?
> - **Install Tailwind (Recommended)** — I'll set it up for `<detected stack>` and continue.
> - **Not now** — tell me how you want styling handled instead.

On "Install", follow the `tailwind-setup` skill, verify it renders, then continue. On "Not now", don't silently fall back to plain CSS — ask what they want and record the answer in `DESIGN.md`. Never install Tailwind without asking; it touches build config.

**Where non-Tailwind code is allowed** (and only here):

- Design tokens: the `@theme` block (v4) or `tailwind.config` (v3), and CSS variables in the one global CSS file.
- Things utilities can't express: `@keyframes`, `@font-face`, `@property`, `::selection`, `::view-transition-*`, complex `@starting-style` blocks. Put them in the global CSS file next to the tokens, never in a component file.
- Dynamic per-frame values: a `style` transform written by a gesture or `useAnimatedStyle` (Reanimated), a CSS variable set from JS.
- Canvas / WebGL / three.js scenes. The scene is code; any HTML UI over it (HUD, menus, loaders) is Tailwind.

## 2. DESIGN.md is the source of truth

Every project gets one `DESIGN.md` at the repo root. Read it before building or changing UI. If it doesn't exist and you're establishing a style, create it (see `design-direction`).

It holds: the direction (product, character, world, moments, signature), tokens (color roles, type scale, spacing, radius, shadows, motion curves and durations), library choices, and learned taste rules (see `learn-taste`). Once a style is locked, reuse it for every new screen. Don't re-derive a palette or type pairing per screen — that is how projects drift.

If `CLAUDE.md` / `AGENTS.md` doesn't point to it, propose adding: `Before building or changing UI, read DESIGN.md.`

## 3. Tokens, never raw values

- Components reference **semantic** tokens only: `bg-surface`, `text-fg-muted`, `border-hairline`, `bg-accent`. Never `bg-blue-600`, never `bg-[#3b82f6]`, never `text-[13px]`.
- Primitives (`--blue-600`) live in the theme and are only referenced by semantic tokens. See `color-system`.
- Arbitrary values (`mt-[13px]`) are a smell. Use the scale. One exception: a measured optical nudge inside a small control.
- Motion curves and durations are tokens too (`ease-out-strong`, `duration-fast`). See `motion-web`.
- In shadcn projects, use its variables (`bg-background`, `text-muted-foreground`, `bg-primary`). See `shadcn-ui`.

## 4. Class hygiene

- `gap-*` with flex/grid, never `space-x-*` / `space-y-*`.
- `size-*` when width equals height.
- `cn()` (clsx + tailwind-merge) for conditional classes; `cva` when a component has real variants. No nested template-literal ternaries.
- Name transitioned properties: `transition-[transform,opacity]`, `transition-colors`. Never `transition-all`.
- `truncate`, `line-clamp-*`, `text-balance` (headings), `text-pretty` (paragraphs), `tabular-nums` (changing numbers).
- `h-dvh` for app shells, `min-h-svh` for heroes, never `h-screen` on mobile layouts.
- Hover styles: Tailwind v4's `hover:` already compiles behind `@media (hover: hover)`. On v3, set `future.hoverOnlyWhenSupported: true`.
- Dark mode through semantic tokens that flip, not `dark:` overrides scattered through components.
- Logical properties for anything that mirrors: `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`.

## 5. Components and libraries

Use what the project already has. Check `package.json` before adding anything. When something new is needed, pick from this list instead of hand-rolling:

| Need | Web | Expo / React Native |
| --- | --- | --- |
| Accessible primitives (dialog, popover, menu, select) | shadcn/ui on Base UI or Radix | native components, Expo Router `Link.Menu` |
| Toasts | Sonner | `sonner-native` or a platform alert |
| Drawer / bottom sheet | Vaul or Base UI Drawer | `presentation: 'formSheet'`, `@gorhom/bottom-sheet` |
| Command menu | cmdk | — |
| Animation | CSS first, then `motion` | Reanimated 4 + Gesture Handler |
| Numbers that tick | NumberFlow | Reanimated text or `react-native-animated-numbers` |
| Charts | Recharts (via shadcn Chart) | Victory Native (Skia) |
| Character / illustration animation | Rive, Lottie | `rive-react-native`, `lottie-react-native` |
| Drag and drop | dnd kit | Gesture Handler + Reanimated |
| Long lists | Virtuoso | FlashList |
| Icons | the project's set, else lucide | the project's set, else `lucide-react-native` |
| State | zustand | zustand |
| Classes | clsx + tailwind-merge + cva | same, with NativeWind |
| Theme switching | next-themes | `useColorScheme` + NativeWind `dark:` via tokens |

A hand-built toast, dropdown or dialog with manual focus handling is a defect — use the primitive.

## 6. Code style

- No comments in UI code. Names carry the meaning. (Third-party files you vendor keep theirs.)
- No new abstractions, wrappers or "design system" layers nobody asked for.
- No features beyond the request. No `console.log`.
- Components: one per file, named export unless the framework needs default (Next.js pages, Expo Router routes).
- Keep the project's language (TS/JS), formatter and lint rules.

## 7. The quality floor

Ship these without announcing them:

- Every interactive element has hover (pointer devices), `active:` press, `focus-visible:` ring, and disabled states.
- Every data view has loading, empty, error and success states.
- Works at 320px wide and at 200% zoom. Touch targets ≥ 44×44pt on touch.
- `prefers-reduced-motion` handled for every animation (`motion-safe:` / `motion-reduce:` or the JS hook).
- Text contrast passes (4.5:1 body, 3:1 large text and UI boundaries).
- Realistic content, not "Lorem ipsum", "John Doe" or `123,456`.

## 8. Verify before you say done

- **Web:** run the dev server, open the page, screenshot it (Playwright or the browser tool if available) at mobile and desktop widths, both themes. Check the console for errors.
- **Expo iOS:** `npx expo run:ios` (or `npx expo start --ios`), then `xcrun simctl io booted screenshot <file>.png` and look at it. Feel (gestures, haptics, springs) needs a real device; say so.
- **Build:** typecheck and lint pass.
- Report what you verified and what you couldn't. Never claim a visual check you didn't run.

## Routing

| Task | Skill |
| --- | --- |
| Build a new app, page or screen set from a brief | `create-ui` |
| Choose a look, palette, type, write DESIGN.md | `design-direction` |
| Install / configure Tailwind or NativeWind | `tailwind-setup` |
| Color, type, spacing, surfaces | `color-system`, `typography`, `layout-spacing`, `ui-polish` |
| Animation on web / in Expo | `motion-web`, `motion-native` |
| Gestures, springs, sheets, materials | `apple-design` |
| Web app on phones | `mobile-web` |
| Accessibility, copy | `accessibility`, `ux-writing` |
| shadcn/ui projects | `shadcn-ui` |
| "It looks AI-generated" | `unslop` |
| Review a screen or flow | `ui-review` |
| Stress-test with worst-case data | `break-ui` |
| Match reference images/videos over a long loop (three.js, films, pixel-close UI) | `reference-match` |
| Posters, static art | `canvas-design` |
| Briefs, personas, flows, IA, forms, onboarding | `ux-strategy` |
| Turn corrections into rules | `learn-taste` |
