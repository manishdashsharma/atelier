---
name: motion-web
description: Build, choreograph and fix web animation the way Emil Kowalski's philosophy demands - gate by frequency, name the purpose, pick the cheapest tool (Tailwind/CSS transition, @starting-style, WAAPI, Motion), transform/opacity only, strong custom easing, exact durations, interruptibility, stagger and multi-element timelines, reduced motion, performance. Use when adding or fixing any animation, transition, hover/press effect, enter/exit, stagger, page-load sequence or success celebration on the web. For Expo/React Native use motion-native; for gestures and springs see apple-design.
---

# Motion on the Web

Two failure modes, the first worse: animating something that shouldn't animate, and animating the right thing with the wrong ingredients. Make the call, state the reason in one line, write the code. Never present motion options as a menu.

## 1. Should it animate?

| Frequency | Decision |
| --- | --- |
| 100+/day — keyboard shortcuts, command palette, tab switches | **No animation.** Stop here. |
| Tens/day — hover, list navigation, toggles | Near-imperceptible (≤150ms) or nothing |
| Occasional — modals, drawers, toasts, dropdowns | Standard animation |
| Rare / first-time — onboarding, success, celebration, completion | The delight budget lives here |

Keyboard-initiated actions never animate. Data the user is reading or acting on doesn't move for style.

## 2. What's the purpose?

Name one: **feedback**, **spatial consistency**, **state indication**, **preventing a jarring change**, **explanation**, or **delight** (rare tier only). Can't name it → don't build it.

## 3. Cheapest tool that works

| Need | Tool |
| --- | --- |
| Hover, press, color, a state you toggle with a class/attribute | Tailwind transition utilities |
| Enter on mount, no JS state | `starting:` variant (`@starting-style`) |
| Predetermined motion that must stay smooth while the page loads | CSS `@keyframes` on transform/opacity |
| Programmatic control, CSS performance, no library | WAAPI `element.animate()` |
| Springs, layout animation, exit animation, gesture values | `motion` (motion.dev) |
| Number that ticks | NumberFlow |
| Character / illustration | Rive or Lottie — never for UI state |

A toast, drawer, dropdown or command menu is a component, not an animation — use the primitive (`ui-conventions` §5).

## 4. Properties

- `transform` and `opacity` only. `clip-path` is the sanctioned third. `height` only for accordions (or animate `grid-template-rows: 0fr → 1fr`).
- Never from `scale-0`. Start at `scale-[0.95]` + `opacity-0`.
- Popovers scale from the trigger (`origin-(--radix-popover-content-transform-origin)` / `origin-(--transform-origin)`); modals stay centered.
- `translate-y-full` moves by the element's own height — prefer percentages to hardcoded px.
- Never drive children's transforms through a CSS variable on the parent; set `transform` on the element.

## 5. Easing and duration

Tokens (in `@theme`, see `tailwind-setup`): `ease-out-strong` `cubic-bezier(0.23, 1, 0.32, 1)`, `ease-in-out-strong` `cubic-bezier(0.77, 0, 0.175, 1)`, `ease-drawer` `cubic-bezier(0.32, 0.72, 0, 1)`. Built-in easings are too weak. Need another curve → take it from easing.dev or easings.co, don't hand-roll one.

| Situation | Easing |
| --- | --- |
| Entering / exiting | ease-out |
| Moving or morphing on screen | ease-in-out |
| Hover / color | `ease` |
| Constant (progress, marquee) | linear |

**Never `ease-in` on UI** — it delays the exact moment the user is watching.

| Element | Duration |
| --- | --- |
| Press feedback | 100–160ms |
| Tooltip, small popover | 125–200ms |
| Dropdown, select | 150–250ms |
| Modal, drawer, sheet | 200–500ms |
| Toast | ~400ms `ease` |
| Marketing / explanatory | can be longer |

UI stays under 300ms except modals, drawers, sheets and toasts. Exits are faster than entrances (enter 250, exit 200).

Springs for drag with momentum, interruptible gestures, things that should feel alive: `{ type: 'spring', duration: 0.4, bounce: 0 }` by default; bounce 0.1–0.3 only when the gesture carried momentum or the moment is playful.

## 6. Interruption

- Transitions, not keyframes, for anything triggered rapidly (toasts, toggles) — transitions retarget, keyframes restart.
- Springs for gestures; they carry velocity.
- Exit the way it entered.
- Asymmetric timing: slow where the user decides (hold-to-confirm 2s linear), fast where the system responds (release 200ms ease-out).

## 7. Reduced motion and pointer gating

Ships with the animation. Movement is opt-in via `motion-safe:`; under `motion-reduce:` keep opacity and color, drop transforms, parallax and autoplay. In JS: `useReducedMotion()`. Hover motion only behind `(hover: hover)` (Tailwind v4 default).

## Recipes (Tailwind)

```tsx
<button className="transition-transform duration-150 ease-out-strong active:scale-[0.97]">Save</button>

<div className="origin-(--radix-popover-content-transform-origin) transition-[transform,opacity] duration-200 ease-out-strong data-[state=closed]:scale-[0.96] data-[state=closed]:opacity-0 starting:scale-[0.96] starting:opacity-0" />

<div className="transition-[opacity,translate] duration-[400ms] ease-[ease] starting:translate-y-full starting:opacity-0 motion-reduce:starting:translate-y-0" />

<div className="grid transition-[grid-template-rows] duration-250 ease-out-strong grid-rows-[0fr] data-[open=true]:grid-rows-[1fr]">
  <div className="overflow-hidden">…</div>
</div>
```

Hold to confirm: a colored overlay with `[clip-path:inset(0_100%_0_0)]` that transitions to `inset(0 0 0 0)` over 2s linear while `:active`, snapping back in 200ms ease-out on release. Tab indicator: one absolutely positioned pill whose `translate`/`width` follows the active tab (childless absolute elements may animate width). Scroll reveal: `clip-path: inset(0 0 100% 0)` → `inset(0)` once, via `IntersectionObserver` or Motion `useInView({ once: true, margin: '-100px' })` — marketing pages only.

Crossfade that shows two objects despite tuning: add `blur-[2px]` during the transition (keep blur < 20px).

## Choreography — several things moving together

Agents choreograph by adding; good choreography cuts moving parts and runs the rest in parallel.

1. **Cast** every moving element: **Lead** (moves first, travels most), **Support** (follows, smaller motion), **Decoration** (fades only, or nothing), **Static**. Two leads = a hierarchy problem motion can't fix.
2. **Relate each pair:** *together* (same object or moment — the default), *overlap* (a stagger, when order means something), *sequence* (only when overlap would look broken: two rich views morphing, something passing through something), or *carry* (animate the parent, children ride along).
3. **Rules:** one entrance per container (if the panel slides in, its items are already there); no stagger on high-frequency UI; never a uniform stagger (vary delay and distance by importance, shrinking gaps); never block interaction; exits are simultaneous, shorter and match their entry; a leaving element leaves the layout immediately so siblings close the gap while it fades (`AnimatePresence mode="popLayout"`); swapping views in one container is a crossfade (`popLayout`), not `sync`.
4. **Budgets:** product UI stagger 30–80ms, whole group ≲ 300ms, stagger only the first handful. Marketing / first-run: 100–150ms steps on 0.5–0.6s entrances.
5. **Sync secondary motion to the moment that matters** — sparkles land with the lead's settle, a pulse fires on the click, not the hover.
6. **Write the timeline before coding:**

| Element | Role | Starts | Duration | Motion | Relationship |
| --- | --- | --- | --- | --- | --- |
| Badge | Lead | 0ms | 500ms | scale 0.9→1 + fade, spring bounce 0.25 | — |
| Title | Support | 120ms | 400ms | fade + 8px rise | overlaps badge |
| CTA | Support | 200ms | 350ms | fade + 6px rise | overlaps title |
| Background | Static | — | — | — | — |

7. Under reduced motion, collapse it: no delays, no movement, opacity only, all together.

Test interruption: re-trigger mid-sequence, click twice fast, switch views while one is opening.

## Celebrations and success moments

The rare tier — spend here. One orchestrated sequence: the lead (checkmark, character, badge) arrives with a spring, the count or streak ticks with NumberFlow, supporting copy follows, an optional burst lands in the last ~20% of the lead's motion. Sound/haptic on the same frame as the visual impact. Total ≤ ~1.2s before the user can act; the continue button is clickable immediately. Reduced motion: a fade and the final state.

## Performance

- CSS animations on transform/opacity run on the compositor and survive a busy main thread; rAF-driven JS (including Motion layout animations) drops frames while the page loads. CSS for predetermined motion, JS for dynamic/interruptible.
- Motion ≥ 14.2 hardware-accelerates `x`/`y`/`scale`; older versions need a full `transform` string. `layout`/`layoutId` always run on the main thread.
- Writing per-frame values: `ref.current.style.transform`, never React state.
- `will-change: transform` only after you see a 1px shift or dropped frames.
- Long lists: virtualize.

## Never ship

| Never | Instead |
| --- | --- |
| `transition-all` | name the properties |
| `scale-0` entrance | `scale-[0.95]` + opacity |
| `ease-in` on UI | `ease-out-strong` |
| Animation on a keyboard/100+/day action | none |
| UI > 300ms without being a modal/drawer/sheet/toast | 150–250ms |
| Keyframes on toasts/toggles | transitions |
| Animating width/height/margin/top/left | transform/opacity |
| `animate-pulse`/`animate-ping` on things that aren't live | remove |
| `hover:scale-105` on cards | color/surface change |
| Missing `motion-reduce` handling | gentler variant |
| Everything entering at once on a rare moment | non-uniform stagger |
| Parent entrance + staggered children | one entrance |

## Output

Write the code, then at most a few lines: the gate result (tier + purpose, and what you rejected), the ingredients (tool, properties, curve, duration), and what to feel-check (play it at 2–5× duration or in DevTools' animation panel, step frame by frame, look again with fresh eyes).
