---
name: reference-match
description: The Cook Loop for ambitious visual builds that must match reference images, screens or videos through long autonomous iteration - three.js / WebGL worlds made entirely in code, shader scenes, code-rendered films and launch videos, games, and pixel-close UI. One intake, then build → render stills → side-by-side → measure → zero-context critics → fix, against a numeric bar, with state files that survive context resets, and the final render held until the user approves the stills. Use when the user attaches references and asks to recreate them in code, says "match the references", "99%", "iterate until it matches", "let it cook", or asks for a multi-hour build.
---

# Reference Match (the Cook Loop)

Adapted from **cook** by Leonxlnx (MIT). Give the agent a target, a bar and time, then let it cook. The references carry the look; the brief sets the bar, rules and time.

## State files — memory across resets

All run state lives in `cook/` at the project root:

| Path | Holds |
| --- | --- |
| `cook/BRIEF.md` | target, bar per dimension, rules, time, deliverable, hardware, permissions, start time |
| `cook/SHOTS.md` | one shot per reference: camera, framing, time of day, what to take from it, what to watch |
| `cook/ROUNDS.md` | the ledger: one entry per round, user feedback inbox, decisions, calibration offset, best-so-far |
| `cook/refs/` | references `R01…` (images), `V01…` (videos) |
| `cook/stills/rNN/`, `cook/compare/rNN/` | renders and side-by-sides per round |

**Resume:** if `cook/BRIEF.md` exists and the run isn't shipped, read BRIEF, SHOTS and the last two ROUNDS entries and start the next round. Do the same after every context compaction. Don't re-ask or rebuild what works.

## 1. Intake (once)

Ask every open question in one message, each with a default (answer by number or "defaults"): what to build, references, bar, time budget (floor or cap), hard rules, deliverable (stills, realtime build, video spec), hardware (GPU), usage limits, what you may download or publish. Write `BRIEF.md` and `ROUNDS.md`. **After intake, never ask again** — decide, log the decision, keep working. The user may be asleep.

## 2. Target

References are the minimum bar, not inspiration. Study each at full size. Write `SHOTS.md`, one row per reference, and a fixed camera preset in code per shot (position, target, FOV, time of day) so every round renders identical framing at the reference's aspect ratio. For UI, a shot is one screen state at a fixed viewport. Motion references: extract frames (`ffmpeg -i V01.mp4 -vf fps=10 f_%04d.png`), contact sheets (`-vf "fps=2,scale=480:-1,tile=6x5"`), and list every effect with timecode, easing, duration and why it works in `cook/MOTION.md`. Take from many; never copy one element 1:1; never name source clips publicly.

## 3. Bar

One number per dimension, not one overall:

| Dimension | Checks | Typical failure |
| --- | --- | --- |
| Composition | framing, scale, horizon, focal point | subject too small, wrong lens |
| Light | direction, softness, shadows, atmosphere | flat light, no haze |
| Color | hue/saturation/brightness per region | grey and washed out, or oversaturated |
| Materials | water, stone, foliage, metal, skin | plastic look, flat water |
| Detail density | near and far, variety, no visible repetition | bare far trees, copy-pasted rocks |
| Motion | timing, easing, transitions, camera | linear moves, jitter |

For UI map them: composition → layout and spacing, materials → type and components, motion → interaction. Stills: a stretch similarity target (99.9% means "not done when it first works"). Video: references score ~8.5/10 → target ≥ 9. Models rate themselves high: when the user gives an estimate, log the gap as a calibration offset and apply it to every later score. Label every number **measured** (a command produced it) or **eyeballed**.

## 4. Rules (defaults; the brief can change them)

- **Zero external assets** when the point is the flex: every mesh, texture, shader and effect generated in code. Anything external gets credited, never hidden.
- **Color matches the references:** cinematic, never grey or washed out, never oversaturated. "Too grey" is the most common feedback — check the pipeline first (output color space, tone mapping, exposure, fog color) before repainting materials.
- **Detail everywhere,** near and far; vary shape, color and scale per instance; render to the horizon; never cut draw distance in final renders. Water and waterfalls must read as real (color, motion, reflections, foam).
- **Weak GPU is no excuse for lower quality.** Realtime preview at low resolution and samples; stills and video rendered offline frame by frame at full quality. Sub-frame accumulation: jitter time (motion blur), light position (soft shadows), lens (depth of field), sub-pixel offset (anti-aliasing), then average. Drive animation from the frame number, not the clock. Measure seconds per frame on a short test before long renders.
- **Sound:** code-made only if it truly holds up; otherwise licensed free music, artist and source credited.
- **Slop ban:** eyebrow labels, mono uppercase text, random serifs, purple gradients, beige, 01/02/03 counters, glowing orbs, shockwave rings, decorative particles, em dashes in on-screen text. Showcase films get no on-screen text.
- **Any HTML UI over the scene** (loader, HUD, controls) is Tailwind (`ui-conventions`).
- Work only inside the project folder. Keep the build runnable at the end of every round.

## 5. Time

Demos get a floor (≥ 8h is normal; "done" after 2h means the bar was read too low). Big builds can take days. Log the start; read the clock every round. Pace usage (~20% of a 5h window per hour, never 100%). Depth over breadth: make one shot exceptional before expanding.

## 6. The loop

Before round 1 build the harness: camera presets, a still renderer to `cook/stills/rNN/S01.png`, the side-by-side script, the color check.

```bash
node <this skill>/scripts/side-by-side.mjs --out cook/compare/r01/all.jpg cook/refs/R01.png cook/stills/r01/S01.png cook/refs/R02.png cook/stills/r01/S02.png
```

Color check: `uv run --with pillow --with numpy <this skill>/scripts/color_check.py ref.png render.png` — mean saturation and brightness on a 4×4 grid, render minus reference; negative saturation delta = greyer than the reference.

Each round:
1. **Focus:** open user feedback first, else the weakest dimension in the weakest shot, then far-distance detail.
2. **Fix it in depth.** Independent parts (terrain, water, foliage, sky, shaders) can go to parallel subagents with clear file ownership; you integrate and keep the ledger.
3. **Render** stills from the presets (contact sheets and short clips for motion).
4. **Side-by-side**, reference left, render right.
5. **Measure** what can be measured: color per region, frame time, seconds per frame.
6. **Critics:** at least two fresh-context subagents that get only the side-by-side images and the rubric — no code, no brief, not your score. Median per dimension; add a critic if they differ by > 10 points. Apply the calibration offset. Your own score is logged, never decisive.
7. **Log** the round in ROUNDS.md (changed, raw and calibrated scores, measured numbers, next focus, best-so-far). Commit locally if the project uses git.
8. **Gate:** send the stills to the user with a short note, and keep going — don't end the turn to wait.
9. **Stop check.** If it fails, start the next round now. If a round lowers a score, fix it or revert to the best round.

Critic prompt (stills):

```text
You are a strict art director seeing this work for the first time.
Each image shows a reference on the left and a render on the right.
Score how close the right side is to the left, 0 to 100, on composition, light, color,
materials, detail density (near and far). 100 means a viewer could not tell which is the reference.
The bar is [99]. Then list the 3 biggest gaps per image: region, what is wrong, what to change.
End with the single weakest area across all images.
```

## 7. Ship (only after the user approves the stills)

Never start the final render or any long export before approval in chat; meanwhile refine and test the pipeline on a few frames. Video defaults: the first frame is impressive (it's the thumbnail), best scene first, a new scene every 6–7s, slow camera moves, no on-screen text, licensed music credited. Check the file (resolution, fps, duration, audio stream with `ffprobe`). Publish only if BRIEF allows; scan for secrets first.

## Stop check

Stop only when every dimension of every shot meets the bar by calibrated critic median, the time floor is reached (capped jobs excepted), and the user approved the stills and the final deliverable is rendered and checked. If a cap or usage limit comes first, finish the round, log it, and report plainly what's still below the bar.

## Never

Ask after intake · render the final before approval · copy one reference element 1:1 · let your own score decide a stop · report a number you didn't measure or a check you didn't run · use 100% of a usage window · publish keys or private data.
