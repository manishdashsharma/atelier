---
name: website-build
description: Run the full workflow for building a website or landing page that does not look AI-made. Decides which of the bundled skills runs before, during and after the build (frontend-design, design-taste-frontend, gsap-*, threejs-*, Emil's motion skills, impeccable, unslop) and enforces a design plan the user approves before any code. Use when the user asks to build, redesign or start a website, landing page, marketing page or one-page site.
---

# Website build

`21st-ui-build` and `21st-ui-review` are for UI inside an existing app. For a website or landing page, this workflow leads and uses the 21st skills only where named below.

Three kinds of skills, in this order: a designer (taste), an animator (motion), a library (finished pieces). Then a review. Each bundled skill keeps its own rules; this skill only decides when each one runs.

## 0. Gather before anything else

Ask for what is missing, in one message:

1. What is sold, and who buys it. One line each.
2. A website the user loves, as a link. If they have none, run `21st-ui-reference` to find real references for each section, or point them to the sources at the end of this file, and wait.
3. What they love about it: fonts, colours, spacing or motion.

Study the reference for feel only. Never copy its content, copy, logo or brand.

## 1. Before you build: the design plan

Load `frontend-design`. For "I know the feeling but not the look", also use `ui-ux-pro-max` if it is installed.

Write a short plan:

- one display font and one body font
- 4 to 6 colours that fit the brand
- the layout of each section, as a list of sections
- the ONE moment on the page that should feel special
- which motion tool each animated section uses (see step 2)

When the user has no clear direction, offer three directions (`21st-ui-explore` can ground them in real references) that differ in page structure, not only in colour or font, each with a small ASCII sketch of the section order. A hero, a card grid, three steps, a dark band and a footer is the default template; at least two directions must break it.

Stop and wait. Only an explicit "yes", "ok", "approve", "go" or a named direction counts as approval. A file path, a question or silence is not approval.

## 2. While it builds

- `design-taste-frontend` runs throughout: real photos and real product screens, few strong moments, and its browser gate on desktop and phone.
- Scroll motion (words appearing on scroll, parallax, pinned sections, smooth scrolling): `gsap-core`, `gsap-scrolltrigger`, `gsap-timeline`, plus `gsap-react` or `gsap-frameworks` for the stack. Check `gsap-performance` before finishing.
- 3D (objects that follow the mouse, a turning product, a planet): `threejs-fundamentals` first, then the specific `threejs-*` skill; `threejs-react-three-fiber` in React; `threejs-performance` always.
- Small interactions (buttons, menus, popovers, toasts, the moments people click): `emil-design-eng` and `animate`; `choreograph` for sequences, `gestures` for drag and swipe.
- Ready-made components (a pricing section, a navbar, a testimonial block): `21st-cli-use` to find and install one from 21st.dev, then restyle it to the approved plan's fonts and colours.
- Ready-made component transitions: use transitions.dev if installed (see Extras).
- A glowing border on the one card that matters, an AI thinking indicator, or a voice-reactive input in React: `libraries-dev-effects`.

Rules for every build:

- real images only, or clear placeholders the user can swap
- no made-up logos, numbers, customer names or reviews
- animation only where it adds something, and every animation respects `prefers-reduced-motion`
- it must work on a phone

## 3. After it's built: review

1. Run `impeccable` (audit, then polish) and fix what it finds.
2. Run `unslop` as a second pass on anything that still reads as generated.
3. Run `review-animations` on the motion, and `fix-layout-shift` if anything jumps while loading.
4. Show screenshots at desktop and phone width.

## 4. Three checks before sharing

1. Open it at phone width. Heavy 3D is often slow on phones: lower quality or swap it for a still image there.
2. Turn on reduce motion and reload. The site must still work and read correctly.
3. Anything borrowed from a reference site has been made the user's own.

## Extras (not bundled)

These are not in this plugin, because of their licence or size. Install one only when the plan needs it, in the user's project:

| Need | Command |
| --- | --- |
| Copy-ready UI transitions (modal, dropdown, toast, tabs, number pop-in) | `npx skills add Jakubantalik/transitions.dev` |
| A style, palette and font-pair library for picking a direction | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` |
| One special effect (ink painting on scroll, rain on glass, 3D sky) | copy the single folder you need from `github.com/MengTo/Skills/tree/main/agent-skills` into `.claude/skills/` |
| A ready-made 3D hero or background section | browse threeui.com, then `npm install @designcodeio/threeui` in a React project |

## Where to find reference sites

Details.so, Awwwards (Sites of the Day), recent.design, Codrops, Hover States, SiteInspire, Pinterest ("website animation", "scroll animation").
