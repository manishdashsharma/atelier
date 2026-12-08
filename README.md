<div align="center">

# Atelier

**A design studio for Claude Code.**
Websites that look made by hand, not made by AI.

[![Version](https://img.shields.io/badge/version-2.1.0-0c5a3e)](.claude-plugin/plugin.json)
[![Skills](https://img.shields.io/badge/skills-53-f2b33d)](skills/)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-13261d)](https://docs.claude.com/en/docs/claude-code/plugins)

[Install](#install) · [How it works](#how-it-works) · [What's inside](#whats-inside) · [Made with it](#made-with-it) · [About me](#about-me)

</div>

---

Most AI-built sites look the same: a violet gradient, three feature cards, a fake testimonial. Atelier gives Claude Code the skills of the people who do this well, Anthropic, Taste, Impeccable, GSAP, Three.js, 21st.dev and Emil Kowalski, plus one workflow skill, `website-build`, that decides which of them runs and when.

## Install

```
/plugin marketplace add manishdashsharma/atelier
/plugin install atelier@atelier
```

Then just ask:

> *"Build a one-page site for my coffee roastery. Here's a site I love: …"*

Skills trigger from what you ask, or call one directly, for example `/atelier:website-build`.

## How it works

```
  1. Gather        what you sell, who buys it, a site you like
        │
  2. Plan          three directions with sketches, fonts, colours,
        │          the one special moment; nothing is built until you say yes
        │
  3. Build         Taste for layout, GSAP for scroll, Three.js for 3D,
        │          Emil's skills for interaction, 21st.dev for components
        │
  4. Review        Impeccable, unslop and the animation reviews,
                   then screenshots at desktop and phone width
```

The rules it keeps throughout: no invented facts, logos, numbers or reviews; real photos or an honest page without them; reduced motion respected; every page phone-ready.

## What's inside

| Stage | Skills |
| --- | --- |
| **Workflow** | `website-build` |
| **Before you build** | `frontend-design` · `21st-ui-reference` · `21st-ui-explore` · `learn-taste` · `prototype` · `pick-ui-library` |
| **Design** | `design-taste-frontend` · `21st-cli-use` · `21st-ui-build` · `libraries-dev-effects` (border beam, thinking orb, voice glow) |
| **Scroll motion** | `gsap-core` · `gsap-scrolltrigger` · `gsap-timeline` · `gsap-plugins` · `gsap-react` · `gsap-frameworks` · `gsap-utils` · `gsap-performance` |
| **3D** | `threejs-fundamentals` · `threejs-geometry` · `threejs-materials` · `threejs-lighting` · `threejs-textures` · `threejs-loaders` · `threejs-animation` · `threejs-interaction` · `threejs-shaders` · `threejs-postprocessing` · `threejs-react-three-fiber` · `threejs-asset-pipeline` · `threejs-performance` |
| **Interaction motion** | `emil-design-eng` · `animate` · `choreograph` · `gestures` · `apple-design` · `animation-vocabulary` · `ask-sonner` |
| **Mobile and native** | `mobile-native` · `animate-expo` · `write-swift` |
| **Review** | `impeccable` · `unslop` · `21st-ui-review` · `review-animations` · `improve-animations` · `find-animation-opportunities` · `remove-animations` · `animation-performance` · `fix-layout-shift` · `break-ui` · `ask-emil` |

`impeccable` also ships five helper agents in `agents/`. The `21st-*` skills need the 21st CLI or MCP and a 21st.dev login (`npx @21st-dev/cli login`).

### Extras, installed separately

These are not bundled, because of their licence or their size.

| Need | Command |
| --- | --- |
| Copy-ready UI transitions | `npx skills add Jakubantalik/transitions.dev` |
| Style, palette and font-pair library | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` |
| One special effect from Meng To | copy one folder from [MengTo/Skills](https://github.com/MengTo/Skills/tree/main/agent-skills) into `.claude/skills/` |
| Ready-made 3D sections | [threeui.com](https://threeui.com), `npm install @designcodeio/threeui` |

## Made with it

- **An AI chat app landing page:** dark and fresh, a chat box that hands off to the app, a pinned scroll section and a border-beam composer.
- **A village government school in Odisha:** English and ଓଡ଼ିଆ, class lists, timings and the UDISE record a parent or an inspector looks for.

## About me

I'm **Manish Dash Sharma**, a Senior Software Engineer building GenAI and full-stack systems, currently at Rightsteps (UK, remote). I build open-source tools such as [ErrorLens](https://github.com/manishdashsharma/ErrorLens), [Zeocloud](https://github.com/manishdashsharma/Zeocloud) and [Imgo](https://github.com/manishdashsharma/Imgo), and products like [Colabrix](https://www.colabrix.in/) and [Doodlix](https://doodlix.io).

I made Atelier because I write backends all day and wanted the sites I ship to look as considered as the code behind them.

[Website](https://www.manishdashsharma.com/) · [GitHub](https://github.com/manishdashsharma) · [LinkedIn](https://www.linkedin.com/in/manish-dash-sharma-0082b8185/) · [X](https://x.com/manishdsharma08)

## Credits

Every skill except `website-build` and `libraries-dev-effects` is the unchanged work of its author. Thank you to Anthropic, Leonxlnx (Taste), Paul Bakaus (Impeccable), Damir Sokolovsky (unslop), GreenSock, CloudAI-X (Three.js), 21st.dev, Libraries.dev and Emil Kowalski. See [CREDITS.md](CREDITS.md) and [`licenses/`](licenses/).
