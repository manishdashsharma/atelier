# UI/UX Skills for Claude Code

A curated set of design and motion skills for building websites that do not look AI-made, plus one workflow skill, `website-build`, that decides which of them runs when.

Say **"build a one-page site for my coffee roastery, here's a site I love: …"** and Claude asks what you sell and to whom, writes a design plan (fonts, colours, sections, the one special moment), waits for your OK, builds it with Taste, GSAP and Three.js where they fit, reviews it with Impeccable and unslop, and shows it at desktop and phone width.

## Install

```
/plugin marketplace add manishdashsharma/ui-ux-skills
/plugin install ui-ux@ui-ux-skills
```

Skills trigger from what you ask, or call one directly, for example `/ui-ux:website-build`.

## What's inside

| Stage | Skills |
| --- | --- |
| Workflow | `website-build` |
| Before you build (taste, plan) | `frontend-design`, `21st-ui-reference`, `21st-ui-explore`, `learn-taste`, `prototype`, `pick-ui-library` |
| While it builds (design) | `design-taste-frontend`, `21st-cli-use` (find and install 21st.dev components), `21st-ui-build`, `libraries-dev-effects` (border beam, thinking orb, voice glow) |
| While it builds (scroll motion) | `gsap-core`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-plugins`, `gsap-react`, `gsap-frameworks`, `gsap-utils`, `gsap-performance` |
| While it builds (3D) | `threejs-fundamentals`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-textures`, `threejs-loaders`, `threejs-animation`, `threejs-interaction`, `threejs-shaders`, `threejs-postprocessing`, `threejs-react-three-fiber`, `threejs-asset-pipeline`, `threejs-performance` |
| While it builds (interaction motion) | `emil-design-eng`, `animate`, `choreograph`, `gestures`, `apple-design`, `animation-vocabulary`, `ask-sonner` |
| Mobile and native | `mobile-native`, `animate-expo`, `write-swift` |
| After it's built (review) | `impeccable`, `unslop`, `21st-ui-review`, `review-animations`, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `animation-performance`, `fix-layout-shift`, `break-ui`, `ask-emil` |

`impeccable` also ships five helper agents in `agents/`. The `21st-*` skills need the 21st CLI or MCP and a 21st.dev login (`npx @21st-dev/cli login`).

## Extras, installed separately

| Need | Command |
| --- | --- |
| Copy-ready UI transitions | `npx skills add Jakubantalik/transitions.dev` |
| Style, palette and font-pair library | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` |
| One special effect from Meng To | copy one folder from [MengTo/Skills](https://github.com/MengTo/Skills/tree/main/agent-skills) into `.claude/skills/` |
| Ready-made 3D sections | [threeui.com](https://threeui.com), `npm install @designcodeio/threeui` |

## Credits

Every skill except `website-build` is the unchanged work of its author. See [CREDITS.md](CREDITS.md) and `licenses/`.
