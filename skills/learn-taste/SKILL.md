---
name: learn-taste
description: Turn the design corrections from a session (explicit corrections, silent edits, repeated nudges, rejections, confirmed choices) into strict rules with their reasons in DESIGN.md, or into lint/token checks, so the next agent doesn't repeat the mistake. Proposes first, writes only what the user approves. Use at the end of a UI session, or when the user says "remember this", "learn my taste", or keeps correcting the same thing.
disable-model-invocation: true
---

# Learn Taste

Every correction is taste the agent didn't have. Written down, it never has to be given twice. This skill writes rules; it never changes component code and never adds a rule the user didn't express.

## Rules

1. **Only the user's taste.** Every rule traces to something they said, edited or confirmed.
2. **Never invent a why.** No reason given → propose one marked *inferred* and get it confirmed.
3. **Propose, then stop.** Write only what's approved.
4. **A check beats a sentence.** If a violation can be matched in code (a banned value, raw hex instead of a token, `transition-all`, `ease-in`), propose a lint rule, a token restriction or a test, plus a one-line rule for the why.
5. **Write for an agent that wasn't here.** Name the component class, the value, the token, the file.

## 1. Collect

Read the whole conversation (and named earlier transcripts under `~/.claude/projects/<project>/` if asked). Five signals:

| Signal | Example |
| --- | --- |
| Explicit correction | "No, semi-transparent shadow, not a border" |
| Silent edit | user changed `duration-300` to `duration-200` in a file you wrote |
| Repeated nudge | "smaller" → "still too big" → "ok" — record where they landed |
| Revert / rejection | "undo that", picked variant B over A |
| Confirmed non-obvious choice | "yes, keep the icon outside the button" |

Skip functional bugs, one-off content and task misunderstandings.

## 2. Filter

Would a fresh agent building a *different* component here make the same mistake? No → skip. Yes → does `DESIGN.md` / `CLAUDE.md` already cover it? Same rule → it failed; rewrite it stricter (a number, a token, "never"). Contradicts → show both, the user picks. Matchable in code → check candidate. Applies across all projects → ask where their global rules live (e.g. `~/.claude/CLAUDE.md`).

## 3. Generalize

Pick the narrowest level that would have prevented the mistake on the next, different component: not the instance ("the pricing card"), not universal ("never borders"), but the class ("Raised surfaces — cards, popovers, menus — use `shadow-raised`, never a solid border"). Strict wording with this codebase's values. Self-test: reading only the rule and its why, would an agent produce what the user wanted?

## 4. Place

Default: `DESIGN.md` under `## Rules`, sectioned Surfaces · Color · Typography · Spacing & layout · Motion · Interaction · Copy. A section over ~40 lines that matters only for some tasks → a project skill with a pointer in DESIGN.md. Make sure CLAUDE.md/AGENTS.md says `Before building or changing UI, read DESIGN.md.`

```md
## Rules

### Surfaces
- **Raised surfaces (cards, popovers, menus) use `shadow-raised`, never a solid border.**
  Why: a border makes them look flat and heavy; the shadow separates them in both themes.
  <!-- 2026-12-01: "no, semi-transparent shadow, not a border" -->
```

## 5. Report and stop

| # | You said | Rule | Why | Where |
| --- | --- | --- | --- | --- |
| 1 | "semi-transparent shadow, not a border" | Raised surfaces use `shadow-raised`, never a border | flat and heavy; shadow adapts to both themes | DESIGN.md › Surfaces |
| 2 | changed `duration-300` → `duration-200` in `dropdown.tsx` | Dropdowns open in 200ms | *inferred:* 300 felt sluggish on a frequent surface | DESIGN.md › Motion |

Then: **Needs your answer** (inferred whys, generalization level, global vs project), **Conflicts**, **Make it a check** (exact config and what it flags today), **Skipped**. Close with: "Say `write all` or `write 1, 3`." No corrections this session → say so in one line.

## 6. Write on approval

Write only approved items, show the diff. For a check, implement and run it; if it flags existing code, report the count and ask before fixing anything.
