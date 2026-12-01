---
name: apple-design
description: Apple's principles for interface design and fluid motion (Designing Fluid Interfaces, Principles of Great Design, UI typography, audio-haptics), applied to web (Tailwind, Pointer Events, Motion) and Expo (Reanimated, Gesture Handler) - instant response, 1:1 direct manipulation, interruptibility, springs, velocity handoff, momentum projection, rubber-banding, spatial consistency, materials and depth, multimodal feedback, reduced motion. Use when building gesture-driven UI, drag/swipe/sheets/carousels, spring animation, translucent chrome, or when the user asks for an Apple-like, iOS-native or "fluid" feel.
---

# Apple Design

An interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant. Springs make this natural because they are interruptible and velocity-aware.

## The eight principles

Reason with these names:

1. **Purpose** — decide what not to build; every feature spends the user's attention.
2. **Agency** — offer choices, easy undo; confirm only the genuinely destructive.
3. **Responsibility** — act in the user's interest: privacy asked at the right moment, harms anticipated.
4. **Familiarity** — build on what people know; things that look the same behave the same.
5. **Flexibility** — adapt to device, context, ability; let people personalize.
6. **Simplicity, not minimalism** — strip the unnecessary, but sometimes adding context simplifies; common path first, advanced one level deeper.
7. **Craft** — every spacing, timing and alignment is a defensible choice; jittery scroll and misaligned icons read as carelessness.
8. **Delight** — the result of the other seven, not confetti on top. Decide the emotion (calm, confident, excited) and reinforce it everywhere.

Tactics that serve them: feedback in four kinds (status, completion, warning, error); wayfinding (where am I, where can I go, how do I get out — never trap the user); controls placed near what they affect; specific labels ("Progress", "Library") over vague ones ("Home").

## Fluid interaction

1. **Response — kill latency.** Highlight on pointer/touch-down, commit on release. Audit debounces, artificial timers, the 300ms tap delay. Feedback is continuous during the gesture, not only at the end.
2. **Direct manipulation.** Track 1:1 and respect the grab offset (never snap the element's center to the finger). Web: Pointer Events + `setPointerCapture`; keep a short position/time history for release velocity.
3. **Interruptibility — the most important principle.** Never lock input during a transition. Always start the new animation from the presentation (live) value, never the target. A closing sheet the user grabs follows the finger. Gesture-driven motion uses springs, not CSS transitions or keyframes. Decompose 2D motion into independent X and Y springs.
4. **Springs over durations.** Think in damping ratio (1.0 = no overshoot) and response (seconds to target, not a duration). Default damping 1.0; ~0.8 only when the gesture carried momentum.

| Interaction | Damping | Response |
| --- | --- | --- |
| Move / reposition | 1.0 | 0.4 |
| Rotation | 0.8 | 0.4 |
| Drawer / sheet | 0.8 | 0.3 |

Web (Motion): `{ type: 'spring', bounce: 0, duration: 0.4 }`; momentum: `bounce: 0.2`. Expo (Reanimated): `withSpring(target, { duration: 400, dampingRatio: 1, velocity })`.

5. **Velocity handoff.** On release, pass the finger's velocity into the spring so there's no seam. Motion and Reanimated take px/s directly; APIs wanting relative velocity get `v / (target − current)`.
6. **Momentum projection.** Choose the snap target nearest where the flick was going, not where it was released:

```js
function project(velocity, decelerationRate = 0.998) {
  'worklet';
  return ((velocity / 1000) * decelerationRate) / (1 - decelerationRate);
}
const target = nearestSnapPoint(current + project(releaseVelocity));
```

7. **Rubber-banding.** Past an edge, resist progressively:

```js
function rubberband(overshoot, dimension, constant = 0.55) {
  'worklet';
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```

8. **Spatial consistency.** Enter and exit along the same path. Anchor menus, popovers and sheets to their trigger. Forward moves content left, back moves it right.
9. **Hint toward the outcome.** Intermediate frames point where things are going.
10. **Gesture details.** ~10px hysteresis before committing to a direction; detect plausible gestures in parallel and cancel losers once intent is clear; pay double-tap delay only where double-tap exists; dismiss on velocity **or** distance (flick velocity > ~0.11 px/ms is enough); ignore extra touch points mid-drag; damp over-drag instead of walls.

## Recipe — draggable sheet (Expo)

```tsx
const y = useSharedValue(0);
const start = useSharedValue(0);

const pan = useMemo(() => Gesture.Pan()
  .activeOffsetY([-10, 10])
  .onStart(() => { cancelAnimation(y); start.set(y.get()); })
  .onUpdate((e) => {
    const next = start.get() + e.translationY;
    y.set(next >= 0 ? next : rubberband(next, HEIGHT));
  })
  .onEnd((e) => {
    const projected = y.get() + project(e.velocityY);
    if (projected > HEIGHT * 0.4) {
      y.set(withSpring(HEIGHT, { duration: 300, dampingRatio: 1, velocity: e.velocityY, overshootClamping: true },
        (done) => { if (done) scheduleOnRN(onClose); }));
    } else {
      y.set(withSpring(0, { duration: 300, dampingRatio: 0.8, velocity: e.velocityY }));
      scheduleOnRN(Haptics.impactAsync, Haptics.ImpactFeedbackStyle.Light);
    }
  }), [onClose]);

const sheetStyle = useAnimatedStyle(() => ({ transform: [{ translateY: y.get() }] }));
const scrimStyle = useAnimatedStyle(() => ({ opacity: interpolate(y.get(), [0, HEIGHT], [1, 0], Extrapolation.CLAMP) }));
```

If the sheet is its own destination, don't build this — use `presentation: 'formSheet'`. On the web, prefer Vaul / Base UI Drawer, which already implement all of the above.

## Materials and depth

- Navigation bars, toolbars and sheets are translucent layers with content scrolling under them: `bg-surface/70 backdrop-blur-xl backdrop-saturate-150` (web), `BlurView` from `expo-blur` (native).
- Material weight encodes hierarchy: heavier for structural regions, lighter for interactive elements. Never stack a light translucent surface on another.
- Bigger surfaces read thicker: stronger blur, deeper shadow.
- Dim to focus (modal + scrim, background pushed back); separate to keep flow (translucent panel, no scrim).
- Text over materials: higher contrast, slightly heavier weight. Color on a solid layer.
- Scroll-edge effects instead of hard dividers: a fade/blur mask only where chrome overlaps content.
- Materialize, don't just fade: animate blur and scale together on enter.

## Multimodal feedback

Causality (obvious cause), harmony (visual, sound and haptic on the same frame), utility (only at meaningful moments: success, error, commit, snap). See haptic table in `motion-native`.

## Typography

Tracking is size-specific (tighter as text grows, body at 0). Leading tracks size inversely. Hierarchy from weight + size + leading together. Respect Dynamic Type / user font size (`rem`, `allowFontScaling`). Default to the system font before a custom one.

## Accessibility

- `prefers-reduced-motion` → cross-fades instead of slides/springs, no overshoot.
- `prefers-reduced-transparency` → solid surfaces, no blur (Tailwind arbitrary variant `[@media(prefers-reduced-transparency:reduce)]:bg-surface`; native: `AccessibilityInfo.isReduceTransparencyEnabled()`).
- `prefers-contrast: more` → near-solid backgrounds with defined borders.
- No full-viewport moving backgrounds, no slow ~0.2Hz loops, ease dark↔light changes.

## Process

Prototype interactively — an interactive demo beats a million static designs. Design interaction and visuals together. Review motion in slow motion and with fresh eyes; test gestures on a real device.

## Quick reference

| Need | Technique |
| --- | --- |
| Default spring | damping 1.0, response 0.3–0.4 |
| Momentum spring | damping ~0.8 |
| Flick landing | `current + project(v)` |
| Interrupt cleanly | start from the live value |
| Boundary | rubber-band |
| Feedback | on press, continuous |
| Translucent chrome | blur layer, content scrolls under |
| Reduced motion | cross-fade |
