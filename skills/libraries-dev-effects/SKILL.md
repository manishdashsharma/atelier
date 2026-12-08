---
name: libraries-dev-effects
description: Add ready-made React effects from Libraries.dev — Beam (an animated glow riding a card's border, npm border-beam), Orb (animated AI "thinking" states that replace a spinner, npm thinking-orbs) and Voice (a sound-reactive glow under a chat input or recording pill, npm voice-glow). Use when the user asks for a border beam, glowing border, animated card border, AI thinking indicator, thinking orb, voice glow, mic-reactive input, or names Libraries.dev, border-beam, thinking-orbs or voice-glow.
---

# Libraries.dev effects

Three MIT packages, zero runtime dependencies, React 18 or newer. Props below are checked against the published types (border-beam 1.4.1, thinking-orbs 0.3.2, voice-glow 0.5.0). If the installed version is newer, read its `dist/index.d.ts` before using a prop not listed here.

Use each one where it earns its place: one beam on the card that matters (the recommended plan, the primary CTA), not on every card. All three respect `prefers-reduced-motion`; do not override that.

## Beam: `border-beam`

```bash
npm install border-beam
```

```jsx
import { BorderBeam } from 'border-beam';

<BorderBeam size="md" colorVariant="colorful" strength={0.7}>
  <PricingCard />
</BorderBeam>
```

| Prop | Values |
| --- | --- |
| `size` | `'md'` \| `'sm'` \| `'line'` \| `'pulse-inner'` \| `'pulse-outside'` |
| `colorVariant` | `'colorful'` \| `'mono'` \| `'ocean'` \| `'sunset'` \| `'forest'` \| `'candy'` \| `'ice'` \| `'gold'` |
| `theme` | `'dark'` \| `'light'` \| `'auto'` |
| `strength` | 0–1, glow intensity |
| `active` | `false` pauses the beam |
| `duration`, `borderRadius`, `brightness`, `saturation`, `glowSize`, `hueRange`, `staticColors` | fine tuning |
| `onActivate`, `onDeactivate` | callbacks |

Pick a `colorVariant` that fits the approved palette; use `mono` when the brand has one accent.

## Orb: `thinking-orbs`

```bash
npm install thinking-orbs
```

```jsx
import { ThinkingOrb } from 'thinking-orbs';

<ThinkingOrb state="searching" size={64} />
```

| Prop | Values |
| --- | --- |
| `state` | `'working'` \| `'searching'` \| `'solving'` \| `'listening'` \| `'connecting'` \| `'weaving'` \| `'composing'` \| `'breathing'` \| `'shaping'` |
| `size` | `64` (chat avatar), `32`, `20` (inline with text); each is tuned separately, do not scale with CSS |
| `theme` | `'auto'` \| `'dark'` \| `'light'` (`auto` reads `data-theme`, a `dark`/`light` class, then `prefers-color-scheme`) |
| `speed` | multiplies the animation clock, default 1 |
| `paused` | freezes the animation |
| `color`, `dots`, `dotSize` | fine tuning |

Map the state to what the AI is actually doing: `searching` while retrieving, `solving` while reasoning, `composing` while writing, `listening` while recording. Swap `state` as the work moves on; do not leave it on one state for the whole request.

## Voice: `voice-glow`

```bash
npm install voice-glow
```

```jsx
import { VoiceBeam, useMicrophone } from 'voice-glow';

const mic = useMicrophone();

<VoiceBeam stream={mic.stream}>
  <ChatInput />
</VoiceBeam>

<button onClick={mic.state === 'live' ? mic.stop : mic.start}>
  {mic.state === 'live' ? 'Stop' : 'Listen'}
</button>
```

Without a microphone, drive it with a level from 0 to 1, as a number or a per-frame getter:

```jsx
<VoiceBeam level={() => meter.current}>
  <Card />
</VoiceBeam>
```

| Prop | Values |
| --- | --- |
| `type` | `'default'` (~350px chat input) \| `'pill'` (~150×44 recording pill) \| `'mobile'` (bottom of a phone screen) |
| `stream` | `MediaStream` to react to; wins over `level` |
| `level` | 0–1 number or getter |
| `colorVariant` | `'colorful'` \| `'mono'` \| `'ocean'` \| `'sunset'` \| `'forest'` \| `'candy'` \| `'ice'` \| `'gold'` |
| `colors`, `bandColors` | up to 7 lobe colours; `{ core, above, mid, below }` |
| `sensitivity`, `threshold`, `attack`, `release` | the input chain: gain, gate, envelope |
| `reach`, `spread`, `flow`, `bend`, `idle` | the shape of the reaction |
| `look` | `'glow'` \| `'dither'` |
| `theme` | `'dark'` \| `'light'` \| `'auto'` |
| `strength`, `active`, `paused`, `scale` | opacity 0–1, on/off, freeze, size |

`useMicrophone()` returns `{ stream, state, error, supported, start, stop }`; `state` is `'idle'` \| `'requesting'` \| `'live'` \| `'denied'` \| `'unsupported'` \| `'error'`. Handle `denied` and `unsupported` in the UI with a plain message.

The microphone needs a secure context (https or localhost), and `mic.start()` must run from a click or tap.

The free package has no `processing` prop. The "processing" beam (glow gathering and sweeping while transcribing or thinking) is Libraries Pro only. For a thinking state in the free tier, pair `VoiceBeam` with a `ThinkingOrb`.

Docs: libraries.dev/beam, libraries.dev/orbs, libraries.dev/voice.
