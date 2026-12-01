---
name: motion-native
description: Build animation in Expo / React Native that feels right on a real device - frequency gate, UI-thread-only motion with Reanimated 4 and Gesture Handler, spring and easing tables, press feedback, sheets, swipe, screen transitions via Expo Router, haptics, Rive and Lottie characters, celebrations, reduced motion, 120fps. Use when animating anything in an Expo app, adding gestures, sheets, haptics, character animation, success screens, or fixing motion that stutters on device.
---

# Motion in Expo

Mobile changes three things: there's no hover, there are two runtimes (motion must live on the UI thread), and the user's finger is on the element — interruptibility and velocity handoff are the baseline, not polish. Make the call, state the reason, write the code.

## Hard rules

1. Run the gate (frequency, purpose) before any code.
2. **Reanimated, not core `Animated`.** No `PanResponder`.
3. Values come from the tables below, not invented.
4. Reduced motion ships with the animation.
5. Feel is judged on a release build on the slowest supported device. Expo Go and the simulator verify layout, not feel.

## 1. Gate

| Frequency | Decision |
| --- | --- |
| 100+/day — tab switches, keyboard, scrolling, settings toggles | None. Platform default. |
| Tens/day — press feedback, row selection | ≤150ms, near-imperceptible |
| Occasional — sheets, modals, toasts, onboarding steps | Standard |
| Rare — success, streaks, celebrations, empty states | Delight budget |

Tabs never slide (`animation: 'none'`). Purpose in one word: feedback, spatial consistency, state indication, preventing a jarring change, explanation, delight.

## 2. Tool — cheapest that works

| Need | Tool |
| --- | --- |
| State change, no gesture (press, toggle, color) | Reanimated CSS transition (`transitionProperty` in style) |
| Loop / multi-stage / on mount | Reanimated CSS animation (`animationName` keyframes) |
| Mount, unmount, list reflow | Layout animations (`entering`, `exiting`, `LinearTransition`) |
| Anything a finger touches or scroll derives | `useSharedValue` + `Gesture` + `useAnimatedStyle` |
| Screen to screen | Expo Router native stack options — never hand-rolled |
| Sheet that is its own screen | `presentation: 'formSheet'` with `sheetAllowedDetents` |
| Tab bar | `NativeTabs` (`expo-router/unstable-native-tabs`) |
| Context menu / peek | `Link.Menu` / `Link.Preview` |
| Large-title header | `headerLargeTitleEnabled` |
| Keyboard-following UI | `react-native-keyboard-controller` |
| Character with states (walking dog, idle, celebrate) | Rive (`rive-react-native`) |
| Illustration, one-shot celebration | Lottie — never for UI state |
| Huge scenes, freeform drawing, particles | `@shopify/react-native-skia` |

Install with `npx expo install` so versions match the SDK. Reanimated 4 needs the New Architecture and `react-native-worklets`; `babel-preset-expo` configures the plugin. `GestureHandlerRootView` wraps the root layout or gestures silently do nothing.

## 3. Properties

- `transform` and `opacity` are free; `width`/`height`/`margin`/`padding`/`flex`/`top` re-run layout every frame. Exception: an absolutely positioned element with no children (a progress fill, a tab pill).
- Never `scale: 0` — start at 0.9–0.97 + opacity 0.
- Transform arrays are ordered: `[{ translateY }, { scale }]`.
- Don't animate Android `elevation` or `BlurView` intensity — crossfade a static layer's opacity.
- `translateY: '100%'` moves by the element's own height.

## 4. Spring or timing

A finger dragging, flinging or releasing → spring. Discrete state change → timing.

| Interaction | Spring |
| --- | --- |
| Default settle, no overshoot | `{ duration: 400, dampingRatio: 1 }` |
| Snap back after drag | `{ duration: 400, dampingRatio: 0.8, velocity }` |
| Sheet / drawer | `{ duration: 300, dampingRatio: 0.8, velocity }` |
| Must not pass an edge | add `overshootClamping: true` |
| Playful arrival (rare tier: badge, character pop) | `{ duration: 500, dampingRatio: 0.6 }` |

```ts
const EASE_OUT = Easing.bezier(0.23, 1, 0.32, 1);
const EASE_IN_OUT = Easing.bezier(0.77, 0, 0.175, 1);
const EASE_SHEET = Easing.bezier(0.32, 0.72, 0, 1);
```

Never `Easing.in` on UI. Durations: press 100–150, toggle/chip 150–200, sheets by spring (~300 perceived), screen transitions = platform default.

## 5. Stay off the JS thread

- Never `setState` from a gesture or scroll handler; shared value → `useAnimatedStyle`.
- `scheduleOnRN(fn, ...args)` (from `react-native-worklets`, replaces deprecated `runOnJS`) only in `onEnd` or a threshold `useAnimatedReaction`, never per frame.
- Never read or write a shared value during render. Use `.get()` / `.set()`.
- Functions called from worklets start with `'worklet'`.
- Wrap gesture builders in `useMemo`.

## 6. Press, not hover

Feedback on press-in, commit on press-out. `scale 0.97` in ~120ms. 44×44pt targets via `hitSlop`, `pressRetentionOffset` for drift. Same scale on both platforms in a custom-designed app (no Android ripple unless Material).

```tsx
function PressableScale({ onPress, children, className }) {
  const [pressed, setPressed] = useState(false);
  return (
    <Pressable onPress={onPress} onPressIn={() => setPressed(true)} onPressOut={() => setPressed(false)} hitSlop={12} pressRetentionOffset={16}>
      <Animated.View
        className={className}
        style={{
          transform: [{ scale: pressed ? 0.97 : 1 }],
          transitionProperty: 'transform',
          transitionDuration: '120ms',
          transitionTimingFunction: 'cubic-bezier(0.23, 1, 0.32, 1)',
        }}
      >
        {children}
      </Animated.View>
    </Pressable>
  );
}
```

## 7. Gestures

Drag-to-dismiss sheet essentials (full recipes in `apple-design`): `onStart` cancels the running animation and captures the current value; `onUpdate` tracks 1:1 with rubber-banding past edges; `onEnd` projects momentum (`current + project(velocity)`) to choose the target and hands the release velocity to the spring. Declare the axis (`activeOffsetY([-10, 10])`) so it doesn't fight scroll. Prefer `ReanimatedSwipeable` for swipe-to-reveal rows.

## 8. Haptics (expo-haptics)

| Moment | Call |
| --- | --- |
| Value ticks past a step (picker, slider detent, segmented control) | `selectionAsync()` |
| Snap home, detent catches, drag commits | `impactAsync(Light)` |
| Heavy landing, destructive fire | `impactAsync(Medium)` |
| Task completed / failed | `notificationAsync(Success / Error)` |

Same frame as the visual, one per semantic event, never per frame or on scroll, never the only feedback. From a worklet: `scheduleOnRN(Haptics.selectionAsync)`.

## 9. Characters with Rive

- One `.riv` file per character (or one file with an artboard per character), each with a state machine whose inputs are the app's states: e.g. `isWalking` (bool), `speed` (number), `celebrate` (trigger), `sleep` (trigger).
- Wrap it once: `<Character id="corgi" state="walking" />` maps app state to state-machine inputs. Screens never touch Rive APIs directly.
- Until the `.riv` files exist, the wrapper renders a static image or simple Reanimated loop in a fixed-size slot, so dropping in the real files changes nothing else.
- Size the canvas explicitly; `fit` contain; pause when off-screen or the app is backgrounded (a looping character on a timer screen still costs battery).
- Under reduced motion, hold a calm idle state instead of walking loops.

## 10. Success and celebration screens

The best ones (Duolingo, Headspace-style) share a shape: one hero object arrives with a spring (character, badge, checkmark) → the reward number ticks up → supporting line fades in → an optional burst (Skia particles or Lottie) lands on the hero's impact frame, with `notificationAsync(Success)` on that same frame → the continue button is usable immediately and doesn't animate. Total ≤ ~1.2s. Write the timeline (see `motion-web` choreography) before coding. Reduced motion: final state with a fade.

## 11. Reduced motion and text scaling

```tsx
const reduced = useReducedMotion();
withSpring(0, { duration: 300, dampingRatio: 0.8, reduceMotion: ReduceMotion.System });
```

Fewer and gentler, not zero: keep opacity/color, drop translation, scale, parallax, overshoot. Screen transitions become `animation: 'fade'`. Text scales — never animate to a hardcoded height; measure with `onLayout` or animate a transform.

## 12. 120fps

ProMotion iPhones cap third-party animation at 60fps unless `CADisableMinimumFrameDurationOnPhone` is true in `ios.infoPlist`. Recent Expo SDKs set it; confirm. Frame budget is then 8ms.

## Never ship

| Never | Instead |
| --- | --- |
| `PanResponder`, core `Animated` for touch | Gesture Handler + Reanimated |
| `setState` per frame | shared values |
| `runOnJS` / `scheduleOnRN` per frame | `onEnd` or `useAnimatedReaction` |
| Animated height/width/margin | transform/opacity |
| `entering` on virtualized rows | `itemLayoutAnimation` or animate the container |
| JS-built screen transitions, sliding tabs | native stack options, `animation: 'none'` |
| Distance-only dismiss | velocity or distance |
| Hard stop at a boundary | rubber-band |
| Haptic per frame / as only feedback | one per commit + visual |
| Judging feel in Expo Go/simulator | release build, slow device |

## Output

Write the code, then a few lines: gate result, ingredients (tool, properties, spring/curve, thread), and what to feel-check on device (flick it, interrupt mid-flight, reverse it, haptic timing).
