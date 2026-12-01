---
name: ux-strategy
description: The UX thinking before and around the pixels - design brief, users and jobs-to-be-done, user flows, information architecture and navigation, form design, onboarding, empty/loading/error/success states, feedback patterns, gamification and habit loops, the laws of UX (Hick, Fitts, Miller, Jakob, Doherty, peak-end, Zeigarnik, von Restorff), heuristic evaluation and usability test plans. Use when framing a new product or feature, mapping screens and flows, designing a form or onboarding, diagnosing drop-off, or planning research.
---

# UX Strategy

Distilled from the designer-skills collection by Owl-Listener (MIT) and standard UX practice. Produce compact, decision-ready artifacts — a page, not a deck — and put them in `docs/ux/` or `DESIGN.md` when the project should keep them.

## Brief (one page)

Problem (in the user's words) · who it's for (one primary user) · the job they hire it for · success metric · constraints · out of scope · risks. If the brief is missing, propose it and confirm.

## Users and jobs

- **JTBD:** "When [situation], I want to [motivation], so I can [outcome]." Design for the situation, not demographics.
- **Proto-persona** only when decisions need a shared reference: goal, context of use, frustrations, what success feels like. Mark it as assumption-based until research confirms it.

## Flows and structure

- **User flow:** entry point → steps → decision points → success and failure ends. Every screen answers: where am I, where can I go, what's here, how do I get out.
- **IA:** group by the user's mental model (card-sort if unsure), name by content not org chart, keep depth ≤ 3 for frequent destinations.
- **Navigation:** mobile apps — tab bar for 3–5 peer destinations, stack for drill-down, sheets for focused tasks, modals only for interruptions. Web apps — sidebar for many sections, top nav for few.

## Forms

Single column; top-aligned labels; field width hints input length; group related fields; mark optional, not required; right input type (≤ 5 options → visible radios/segmented, more → select/combobox, dates → picker or segmented inputs); validate on blur and submit, errors below the field saying how to fix; multi-step forms show progress, keep data on back, save progress; remove every field you can; review step for high-stakes submissions.

## Onboarding

Get to the first moment of value fast; defer signup when possible; ask permissions in context, at the moment they're needed, with the reason; teach through doing (empty states that invite the first action) rather than tours; personalize with one or two questions only if the answers change what the user sees.

## States

Every screen designs: **first-run empty** (what this is + one action), **loading** (skeletons that match the layout; spinners only for short unknown waits; show progress for long ones), **partial**, **error** (what failed + how to recover, in place), **offline**, **success** (confirm with the action's verb; celebrate only rare achievements), **filtered empty** (name the query, offer clear).

## Feedback and motivation

- Four feedback kinds: status, completion, warning, error. Respond within ~100ms (Doherty: keep the loop under ~400ms or show progress).
- Habit loops (streaks, rewards, collections, currencies) must serve the user's goal, not just engagement: rewards follow real completion; streaks forgive (freeze, grace); no dark patterns (fake scarcity, confirm-shaming, hidden cancel).
- **Peak-end:** people judge an experience by its best moment and its end — invest in the completion screen. **Zeigarnik:** visible progress on unfinished tasks pulls people back. **Goal gradient:** show how close they are.

## Laws of UX (use as reasons, not decoration)

| Law | Use |
| --- | --- |
| Hick | fewer, clearer choices; progressive disclosure |
| Fitts | big, close targets for frequent actions; primary action in the thumb zone on phones |
| Miller | chunk information; don't rely on memory |
| Jakob | match conventions users know from other apps |
| Von Restorff | the one thing that must be noticed looks different — only one |
| Tesler | complexity has to live somewhere; absorb it in the system, not the user |
| Proximity / similarity / common region | grouping by space, look and container |
| Aesthetic-usability | polish buys patience, not a pass on usability |

## Evaluation

- **Heuristic evaluation:** walk each task as a new and an expert user against Nielsen's 10 heuristics; log heuristic, location, severity 0–4, recommendation. Pair with `ui-review` for the code-level pass.
- **Usability test plan:** goal and questions, 5 participants per round for qualitative, realistic task scenarios (no hints in the wording), success criteria per task, what to measure (completion, time, errors, confidence), and a script with neutral prompts.
- **Analytics read:** rule out tracking artifacts first; find where in the funnel people drop; then form a hypothesis and test it.

## Output

Short markdown artifacts: brief, flow (Mermaid `flowchart` is fine), screen inventory with states, IA tree, or a test plan — whichever the question needs. Then hand off to `design-direction` / `create-ui` for the visual work.
