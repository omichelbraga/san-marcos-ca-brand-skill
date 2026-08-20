# AGENTS.md — City of San Marcos brand

Read this before producing anything for the City of San Marcos, a City
department, or the San Marcos Fire Department. Full detail lives in
`plugins/san-marcos-brand/skills/san-marcos-brand/`.

## Route by deliverable

| Building | Read |
|---|---|
| Web page, HTML document, print-to-PDF, email | `references/html-css.md` |
| Word document, letterhead, memo, report | `references/word.md` |
| PowerPoint deck | `references/powerpoint.md` |
| Excel workbook, tracker, dashboard | `references/excel.md` |
| Palette, type, voice, contact block | `references/brand-core.md` |

All paths are relative to
`plugins/san-marcos-brand/skills/san-marcos-brand/`.

## Non-negotiables

1. **Never use the City seal.** It belongs to the City Clerk's Office. Do not add
   it, do not source the art, do not offer it. Use the logo; the two never appear
   together.
2. **Clear space is half the logo height** on all four sides. Nothing enters it.
3. **Full colour is the default logo treatment.** Two-colour, one-colour, black
   and reversed exist only where the medium forces them. Never recolour,
   distort, add effects, or place the colour logo on a busy background.
4. **The web domain is `www.sanmarcosca.gov`.** The 2020 PDF's
   `www.san-marcos.net` is dead. Footer:
   `1 Civic Center Drive | San Marcos, CA 92069 | 760-744-1050`
5. **Source Sans Pro is the typeface.** Never Calibri, Arial, Corbel, Trebuchet
   MS or Times New Roman. Scala Sans and Nexa live inside the logo art only.
6. **The compass alone needs Communications approval**, in any colour. The
   half-compass bleeds off the **left** edge only, in warm gray or white.
7. **San Marcos Fire is a separate sub-brand.** Its badge never pairs with the
   City logo or seal.
8. **Plain language.** Friendly, welcoming, jargon-free, APA style.

## Palette

```
PRIMARY    Deep Sky Blue #005670   Poppy #BA5826
SECONDARY  Sunset #F1B434   Coastal Blue #7FA9AE   Dusty Violet #A2789C
           Pistachio #A9C47F   Warm Gray #CBC4BC
TERTIARY   Ocean #115E67   Paprika #9E2A2B   Rich Gray #A59C94
```

Deep Sky Blue carries headings, rules and bars. Poppy is the accent and link
colour. The rest give **categorical** separation only — they do not encode
good/bad.

White text is legible only on Deep Sky Blue, Poppy, Dusty Violet, Ocean and
Paprika. Sunset, Coastal, Pistachio and Warm Gray need dark ink.

## Type ladder

Ported from the City's real Word styles, so Word and HTML output match.

| Level | Size | Colour | Treatment |
|---|---|---|---|
| Cover title | 44 pt | Deep Sky Blue | Semibold, CAPS, 0.9× |
| Cover subtitle | 22 pt | Poppy | Semibold, CAPS |
| H1 | 16 pt | Deep Sky Blue | Semibold, CAPS |
| H2 | 14 pt | Coastal Blue | Semibold, CAPS |
| H3 | 12 pt | Poppy | Bold, CAPS |
| H4 | 11 pt | Coastal Blue | Semibold italic |
| H5 | 11 pt | Poppy | Semibold, indented |
| Body | 11 pt | Black | Regular |
| Table header | 10 pt | White on Deep Sky Blue | Semibold, CAPS |

## Tables

No grid. Header row white caps on Deep Sky Blue. Hairline row rules in Warm
Gray. Deep Sky Blue rule under the total. Numerics right-aligned with tabular
figures. Label column roughly twice the width of the numeric ones.

## Traps that will bite you

- **`.dotx` → `.docx` is not a rename.** The content type still says
  *template*, and Word calls the file corrupt. `officecli validate` passes
  anyway. Use `scripts/dotx_to_docx.py`.
- **The City `Template.pptx` is off-brand out of the box** — the master and 6 of
  11 layouts hardcode Calibri/Corbel/Trebuchet/Times over the correct theme
  fonts. Run `scripts/fix_pptx_fonts.py`. Use the template's 9-slide structure;
  do not delete slides and rebuild.
- **`officecli add --type table` puts an empty paragraph in every cell.** Your
  content becomes the *second* paragraph, so styling `p[1]` hits the invisible
  one and rows come out double height.
- **Excel `gridlines=false` is accepted, reads back, and never reaches the
  file.** Use the `raw-set` recipe in `references/excel.md`.
- **Excel chart `data=` is not a range** — that's `dataRange`. Series colour
  must be set on the series, not the chart.

## Known-bad source material

Carry these forward; do not silently correct them.

- SMFD palette (guidelines 8.1) is internally inconsistent and does not match
  the badge art.
- The full-colour compass raster art is a few points off the published palette
  on every colour; the SVG follows the documented values.
- `folHlink` `#8064A2` is Office's default purple, not a brand colour.
- Excel has **no** official City template; the convention here is derived and
  unapproved. Say so on handover.
