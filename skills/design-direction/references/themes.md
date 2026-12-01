# Theme presets

Ten ready palettes for when the user wants a look fast — decks, documents, reports, quick prototypes. Adapted from Anthropic's theme-factory skill (Apache 2.0). For product UI, prefer a direction derived from the product (`SKILL.md` §3); use these as a starting point, then build full ramps with `color-system`.

How to use: show the list, let the user pick (or ask for a custom one), then map the four colors onto semantic roles (`bg`, `surface`, `fg`, `accent`), check contrast, and swap the fonts for well-made web fonts in the same spirit (the originals are system fallbacks).

| Theme | Colors | Headings / body | Fits |
| --- | --- | --- | --- |
| Ocean Depths | navy `#1a2332`, teal `#2d8b8b`, seafoam `#a8dadc`, cream `#f1faee` | sans bold / sans | professional, calm, maritime |
| Sunset Boulevard | burnt orange `#e76f51`, coral `#f4a261`, warm sand `#e9c46a`, deep teal `#264653` | serif bold / sans | warm, vibrant, creative |
| Forest Canopy | forest `#2d4a2b`, sage `#7d8471`, olive `#a4ac86`, ivory `#faf9f6` | serif bold / sans | grounded, natural, wellness |
| Modern Minimalist | charcoal `#36454f`, slate `#708090`, light gray `#d3d3d3`, white `#ffffff` | sans bold / sans | neutral, corporate |
| Golden Hour | mustard `#f4a900`, terracotta `#c1666b`, warm beige `#d4b896`, chocolate `#4a403a` | sans bold / sans | autumnal, rich, hospitality |
| Arctic Frost | ice blue `#d4e4f7`, steel blue `#4a6fa5`, silver `#c0c0c0`, white `#fafafa` | sans bold / sans | healthcare, clean tech |
| Desert Rose | dusty rose `#d4a5a5`, clay `#b87d6d`, sand `#e8d5c4`, burgundy `#5d2e46` | sans bold / sans | soft, sophisticated, fashion |
| Tech Innovation | electric blue `#0066ff`, cyan `#00ffff`, dark gray `#1e1e1e`, white `#ffffff` | sans bold / sans | bold tech, launches |
| Botanical Garden | fern `#4a7c59`, marigold `#f9a620`, terracotta `#b7472a`, cream `#f5f3ed` | serif bold / sans | fresh, organic, food |
| Midnight Galaxy | deep purple `#2b1e3e`, cosmic blue `#4a4e8f`, lavender `#a490c2`, silver `#e6e6fa` | sans bold / sans | dramatic, night, entertainment |

Some presets sit close to the defaults `SKILL.md` §5 warns about (cream backgrounds, purple gradients). Fine when the user picks them; don't reach for them unprompted.

## Custom theme

Same shape: a name that describes the mood, four to five named colors with roles, a heading and body face, and what it fits. Show it for approval, then apply.
