---
name: tailwind-setup
description: Detect, install and configure Tailwind CSS (v4 web) or NativeWind (Expo / React Native), and set up the token layer — @theme colors, type scale, radius, shadows, easing and durations — so every other UI skill has tokens to use. Use when a project has no Tailwind, when the user agreed to install it, when tokens need wiring into Tailwind, or when Tailwind classes "do nothing".
---

# Tailwind Setup

Install only after the user said yes (see `ui-conventions` §1). Detect the stack, set up the matching path, wire the tokens, prove it renders.

## 1. Detect

Read `package.json` and the config files.

| Signal | Stack | Path |
| --- | --- | --- |
| `next` | Next.js | Web v4 via PostCSS |
| `vite` (React, Vue, Svelte) | Vite | Web v4 via `@tailwindcss/vite` |
| `astro`, `@remix-run/*`, `@react-router/*`, `@tanstack/start` | other web | Web v4, framework's official guide |
| `expo` or `react-native` | Expo / RN | NativeWind |
| no `package.json`, a single `.html` | prototype | Play CDN, prototypes only |

Use the project's package manager (lockfile: `pnpm-lock.yaml` → pnpm, `bun.lock` → bun, `yarn.lock` → yarn, else npm). If `tailwindcss` is already there at v3, keep v3 — don't migrate unless asked. If a framework's setup has changed since this was written, follow its current official docs; the token rules below still apply.

## 2. Web — Tailwind v4

**Vite**

```bash
npm install tailwindcss @tailwindcss/vite
```

```js
import tailwindcss from '@tailwindcss/vite';
export default defineConfig({ plugins: [react(), tailwindcss()] });
```

**Next.js / PostCSS**

```bash
npm install tailwindcss @tailwindcss/postcss postcss
```

```js
export default { plugins: { '@tailwindcss/postcss': {} } };
```

Then in the one global CSS file (`src/index.css`, `app/globals.css`):

```css
@import "tailwindcss";
```

Add `clsx`, `tailwind-merge` and a `cn()` helper if the project has none. Add `class-variance-authority` only when a component has real variants. If the user wants shadcn/ui, run `npx shadcn@latest init` instead — it does all of this (see `shadcn-ui`).

## 3. Expo / React Native — NativeWind

```bash
npx expo install nativewind react-native-reanimated react-native-safe-area-context
npm install -D tailwindcss prettier-plugin-tailwindcss
npx tailwindcss init
```

Check which Tailwind major the installed NativeWind supports (NativeWind v4 pairs with Tailwind v3; v5 targets Tailwind v4) and follow its install guide for that pair. The pieces are always the same:

- `tailwind.config.js` with `content` covering `app/**` and `components/**`, and `presets: [require('nativewind/preset')]`.
- `global.css` with the Tailwind directives, imported once in `app/_layout.tsx`.
- `babel.config.js` with `jsxImportSource: 'nativewind'` on `babel-preset-expo` and the `nativewind/babel` preset.
- `metro.config.js` wrapped with `withNativeWind(config, { input: './global.css' })`.
- `nativewind-env.d.ts` with `/// <reference types="nativewind/types" />` in TypeScript projects.

Restart Metro with `npx expo start -c` after setup. Classes that "do nothing" are almost always a missing Babel preset, a Metro wrapper, an uncovered `content` glob, or a stale cache.

Native limits to remember: no `hover:` (use `active:` on `Pressable`), shadows differ per platform, `gap` works, percentages in `translate` work, animations still go through Reanimated (see `motion-native`).

## 4. Prototype — Play CDN

```html
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
<style type="text/tailwindcss">
  @theme { --color-accent: oklch(0.62 0.17 250); }
</style>
```

Single-file explorations, variant pickers and `break-ui` toggles only. Never production.

## 5. Wire the tokens

Tokens come from `DESIGN.md` (`design-direction`). Two tiers: primitives, then semantic roles that components use. In v4:

```css
@import "tailwindcss";

@theme {
  --color-gray-1: oklch(0.99 0.002 250);
  --color-gray-12: oklch(0.21 0.01 250);
  --color-blue-9: oklch(0.6 0.17 250);

  --font-sans: "Geist", ui-sans-serif, system-ui, sans-serif;
  --font-display: "Fraunces", ui-serif, Georgia, serif;

  --text-body: 1rem;
  --text-body--line-height: 1.55;
  --text-title: 1.75rem;
  --text-title--line-height: 1.2;
  --text-title--letter-spacing: -0.015em;

  --radius-control: 0.625rem;
  --radius-card: 1rem;

  --shadow-raised: 0 0 0 1px oklch(0 0 0 / 0.06), 0 1px 2px oklch(0 0 0 / 0.06), 0 4px 12px oklch(0 0 0 / 0.04);

  --ease-out-strong: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out-strong: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
}

@theme inline {
  --color-bg: var(--bg);
  --color-surface: var(--surface);
  --color-fg: var(--fg);
  --color-fg-muted: var(--fg-muted);
  --color-hairline: var(--hairline);
  --color-accent: var(--accent);
  --color-on-accent: var(--on-accent);
}

:root {
  --bg: var(--color-gray-1);
  --surface: oklch(1 0 0);
  --fg: var(--color-gray-12);
  --fg-muted: oklch(0.5 0.01 250);
  --hairline: oklch(0.21 0.01 250 / 0.08);
  --accent: var(--color-blue-9);
  --on-accent: oklch(0.99 0 0);
}

.dark {
  --bg: oklch(0.17 0.006 250);
  --surface: oklch(0.21 0.006 250);
  --fg: oklch(0.96 0.003 250);
  --fg-muted: oklch(0.7 0.01 250);
  --hairline: oklch(1 0 0 / 0.08);
  --accent: oklch(0.7 0.14 250);
  --on-accent: oklch(0.2 0.02 250);
}

@layer base {
  html { -webkit-tap-highlight-color: transparent; }
  body { @apply bg-bg text-fg font-sans antialiased; }
}
```

This yields `bg-surface`, `text-fg-muted`, `border-hairline`, `text-title`, `rounded-card`, `shadow-raised`, `ease-out-strong`. Values above are placeholders showing the shape; real values come from the direction.

Pick **one** dark-mode mechanism (`.dark` class via `@custom-variant dark (&:where(.dark, .dark *));`, or the OS media query) and use it everywhere.

In v3 / NativeWind, the same tokens go in `theme.extend` of `tailwind.config.js`, with semantic colors pointing at CSS variables (`fg: 'rgb(var(--fg) / <alpha-value>)'` on web; on native use NativeWind's `vars()` for theme switching).

## 6. Prove it

Render one element using a semantic token (`<div className="bg-accent text-on-accent rounded-card p-4">`) and look at it — screenshot on web, simulator screenshot on Expo. Toggle dark mode and look again. Typecheck. Only then report done, naming the files you changed.
