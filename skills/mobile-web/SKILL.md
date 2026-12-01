---
name: mobile-web
description: Make a web app feel native on a phone - sticky hover, tap highlight flash, 100vh bug, input zoom, laggy taps, pull-to-refresh hijacking, notch and safe areas, long-press text selection, carousel scroll axis, status bar color, PWA baseline - all as Tailwind and meta-tag fixes. Use when a web app or PWA is built for or reviewed on mobile, or "works in Chrome but feels wrong on my phone". For Expo apps use motion-native and layout-spacing.
---

# Mobile Web

Most "janky on mobile" reports aren't animation problems — they're a tap delay, a gray flash, or a hover that won't let go. None of these reproduce in desktop device emulation. Media queries over device sniffing; never disable zoom.

## Baseline (ship before the first component)

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content" />
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a0a0a" />
<meta name="color-scheme" content="light dark" />
```

```css
@layer base {
  html {
    -webkit-tap-highlight-color: transparent;
    -webkit-text-size-adjust: 100%;
    overscroll-behavior: none;
  }
  input, textarea, select { font-size: max(16px, 1rem); }
  button, a, [role="button"] { touch-action: manipulation; }
  button, [role="button"] { user-select: none; -webkit-user-select: none; }
}
```

In Next.js set `viewport` / `themeColor` through the `viewport` export. `theme-color` matches the top of the page (the header background), per scheme. Drop `overscroll-behavior: none` on `html` if the app is a document where pull-to-refresh is welcome.

## Symptom → fix

| Problem | Fix |
| --- | --- |
| Hover stuck after tap | Tailwind v4 `hover:` is already gated; v3: `future.hoverOnlyWhenSupported`. Press feedback via `active:` |
| Gray/blue flash on tap | tap highlight transparent (baseline), then give every tappable its own `active:` state |
| Wrong height / bottom button under the URL bar | `h-dvh` for app shells and drawers, `min-h-svh` for heroes, never `h-screen` |
| Page zooms into an input | 16px inputs (`text-base sm:text-sm`); never `maximum-scale=1` |
| Taps feel laggy | `touch-manipulation` + feedback on `active:`/`pointerdown`, not `click` |
| Pull-to-refresh hijacks scroll | `overscroll-none` on root, `overscroll-contain` on inner scrollers |
| Content stops at the notch | `viewport-fit=cover` + `pt-[env(safe-area-inset-top)]`, `pb-[calc(1rem+env(safe-area-inset-bottom))]` on fixed chrome |
| Long-press selects button text | `select-none [-webkit-touch-callout:none]` on controls only, never `body` |
| Carousel scrolls the page vertically | `touch-pan-y` on the carousel, `touch-none` only on surfaces that own every axis; or native `snap-x snap-mandatory` + `snap-start` |
| Status bar wrong color | `theme-color` per scheme; update it from JS if the theme toggles by class |

## Inputs

Set the keyboard: `inputMode="numeric"` for codes, `"decimal"` for amounts, `type="email"` / `"tel"`, `autoCapitalize="none"` + `autoCorrect="off"` on usernames and codes, `enterKeyHint="send" | "search" | "done"`, valid `autoComplete` tokens (`one-time-code`, `email`, `current-password`).

## Press feedback

```tsx
<button className="touch-manipulation select-none transition-transform duration-100 ease-out-strong active:scale-[0.97]">
```

## Test on hardware

Run the dev server on `0.0.0.0`, open it by LAN IP. iOS: Safari → Develop → device. Android: `chrome://inspect`. Test an older phone, with the keyboard open, once in landscape, and as an installed PWA if that's a target. The Xcode simulator is better than emulation but still misses touch feel. Report which fixes you verified from code and which need a phone.

## Never ship

`user-scalable=no` / `maximum-scale=1` · ungated hover · `h-screen` app shells · `100dvh` on a marketing hero (layout shifts — use `svh`) · press feedback only on click · `touchmove` + `preventDefault` to stop overscroll · `select-none` on `body` · `touch-none` on something users scroll past · `env()` without `viewport-fit=cover` · one `theme-color` for both schemes · user-agent sniffing.
