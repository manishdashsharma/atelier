---
name: canvas-design
description: Create museum-quality static visual art - posters, covers, art prints, brand visuals, social images - as PNG or PDF, by first writing a design philosophy (an aesthetic movement) and then expressing it on a canvas with minimal text and master-level craft. Use when the user asks for a poster, artwork, cover, visual identity piece or other static design rather than an interactive UI.
---

# Canvas Design

Adapted from Anthropic's canvas-design skill (Apache 2.0). Two steps: write a design philosophy, then express it visually. Output `.md` (the philosophy) and `.png` / `.pdf` (the work). Original work only — never imitate a living artist's signature style or copy existing pieces.

## 1. The philosophy (`<name>-philosophy.md`)

A visual worldview, not a layout or template.

- **Name the movement** (1–2 words): "Concrete Poetry", "Chromatic Silence", "Analog Meditation", "Geometric Silence", "Organic Systems".
- **Four to six paragraphs** on how it shows through space and form, color and material, scale and rhythm, composition and balance, hierarchy. Each aspect once, no repetition.
- Stress craftsmanship repeatedly: the work must look meticulously crafted, labored over for countless hours by someone at the top of their field.
- Leave interpretive room. Keep it generic enough to apply anywhere; the subject comes next.

Example shape — *Concrete Poetry:* communication through monumental form and bold geometry; massive color blocks, sculptural type (huge single words, tiny labels), brutalist spatial divisions; text as rare, powerful gesture.

## 2. The subtle reference

Identify the conceptual thread in the request and weave it in quietly — someone who knows the subject feels it; everyone else sees a masterful composition. Like a jazz musician quoting another song.

## 3. The canvas

- 90% visual, 10% essential text. Text is a visual element: whisper-quiet labels or one bold typographic gesture, by context. Usually thin weights.
- Repeating patterns, perfect shapes, systematic marks, layered accumulation that rewards long viewing — the visual language of a diagram from an imaginary discipline. A limited, intentional palette.
- Nothing overlaps unintentionally, nothing touches or falls off the edge; generous margins. Non-negotiable.
- Fonts: use distinctive, well-made open-licensed fonts (download if needed, e.g. Google Fonts); different faces per role when text appears.
- Build with code: Python (Pillow, Cairo via `uv run --with pycairo`, ReportLab for PDF), or HTML/SVG + Tailwind rendered to PNG/PDF with Playwright. Render at print resolution (≥ 3000px on the long side for PNG).
- Sophisticated even for playful subjects (a movie, a game, a kids' brand) — art, not cartoon.

## 4. Refine, don't add

Assume the user already said: "It isn't perfect enough. It must be pristine, a masterpiece of craftsmanship." Take a second pass that refines what exists — alignment, spacing, tonal balance, type details — rather than adding new elements. If the instinct is to draw another shape, ask instead: how can what's here be more of a piece of art? Look at the rendered file before delivering.

## Multi-page

Extra pages are distinct twists on the same philosophy, like spreads in a coffee-table book that tell a quiet story. Bundle in one PDF or numbered PNGs.

## Themes

If the user wants a ready palette, offer the presets in `design-direction/references/themes.md`.
