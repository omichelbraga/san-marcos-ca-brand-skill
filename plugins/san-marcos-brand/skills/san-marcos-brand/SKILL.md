---
name: san-marcos-brand
description: Build or check City of San Marcos branded deliverables — HTML/CSS document systems and web pages, Word documents, PowerPoint decks, and Excel workbooks. Use whenever work is for the City of San Marcos, a City department, or the San Marcos Fire Department; when someone asks for City letterhead, a report, memo, deck, dashboard, or spreadsheet; or when asked whether something is on-brand. Carries the official palette, typography, logo art as embedded base64 and SVG, and the layout rules from the Brand Identity Guidelines.
---

# City of San Marcos Brand

Everything needed to produce on-brand City deliverables without hunting for
assets. Logo art ships embedded — nothing to upload, nothing to host.

## Route by deliverable

| Building | Read |
|---|---|
| Web page, HTML document, print-to-PDF, email | `references/html-css.md` |
| Word document, letterhead, memo, report | `references/word.md` |
| PowerPoint deck | `references/powerpoint.md` |
| Excel workbook, tracker, dashboard | `references/excel.md` |
| Any of the above — palette, type, voice, contact block | `references/brand-core.md` |

Read `references/brand-core.md` first for anything non-trivial; it holds the
rules the other files assume.

## Non-negotiables

These are the rules that get broken most. Check them before you ship.

1. **Never use the City seal. It is not ours to use.** The seal belongs to the
   City Clerk's Office, which is the only body that places it on documents. Do
   not add it to a deliverable, do not source the art, and do not offer it as an
   option. If someone asks for the seal, route them to the City Clerk. Use the
   **logo** instead — and note the logo and the seal never appear together
   anyway.
2. **Clear space is half the logo height on all four sides.** Nothing — text,
   rules, other logos — enters it.
3. **Full colour is the default logo treatment.** Two-colour, one-colour,
   black, and reversed exist only where the medium forces them. Never recolour,
   distort, add effects, or place the colour logo on a busy background.
4. **The web domain is `www.sanmarcosca.gov`.** The 2020 PDF's
   `www.san-marcos.net` is dead. Standard footer:
   `1 Civic Center Drive | San Marcos, CA 92069 | 760-744-1050`
5. **Source Sans Pro is the typeface.** Never Calibri, Arial, Corbel, Trebuchet
   MS, or Times New Roman — the City's own PowerPoint template is wrong about
   this; do not copy it. Scala Sans and Nexa live inside the logo art only, not
   in documents.
6. **The compass alone needs Communications approval** — in any colour. The
   *one-colour* mark standalone is warm gray or white; the *full-colour* mark
   may also stand alone "in some instances" (guidelines 2.10). The half-compass
   bleeds off the **left** edge only, in warm gray or white.
7. **San Marcos Fire is a separate sub-brand.** Its badge never pairs with the
   City compass logo or the seal, and it uses its own palette.
8. **Plain language.** Friendly, welcoming, jargon-free, APA style. Say what
   happened, what it means for the reader, what they do next.

## Assets

| File | What it is |
|---|---|
| `assets/sanmarcos.css` | The design system — tokens, type ladder, components, print rules |
| `assets/logos.css` | Logo lockups as base64 data URIs (colour, white, black, grayscale, SMFD badge) |
| `assets/compass.svg` | One-colour compass as inline SVG — recolours via `color:`, star knocked out to transparency |
| `assets/compass-color.svg` | Full-colour compass — four palette quadrants on a Deep Sky Blue disc, opaque white star |
| `scripts/build_assets.py` | Regenerates `logos.css` from the official PNGs |
| `scripts/build_compass.py` | Regenerates both compass SVGs from shared geometry |
| `scripts/fix_pptx_fonts.py` | Strips hardcoded fonts from a PowerPoint template |
| `scripts/dotx_to_docx.py` | Converts a `.dotx` to a real `.docx` (renaming is not enough) |
| `templates/letterhead.html` | Letter with half-compass bleed and footer bar |
| `templates/report.html` | Cover + body + stat tiles + table |
| `templates/dashboard.html` | KPI tiles, CSS bar chart, data table |

`assets/logos.css` and `assets/compass.svg` are self-contained: no CDN, no
hosting, works offline and inside email and sandboxed viewers. Total logo
payload is ~124 KB.

**Never re-encode logo art by hand.** Run
`python scripts/build_assets.py --src <folder-with-logos.zip>` to regenerate
`logos.css` from the official PNGs, and `python scripts/build_compass.py` to
regenerate both compass SVGs from one shared set of geometry constants.

## Colours

Full table with PMS/CMYK in `references/brand-core.md`. Hex, in palette order:

```
PRIMARY    Deep Sky Blue #005670   Poppy #BA5826
SECONDARY  Sunset #F1B434   Coastal Blue #7FA9AE   Dusty Violet #A2789C
           Pistachio #A9C47F   Warm Gray #CBC4BC
TERTIARY   Ocean #115E67   Paprika #9E2A2B   Rich Gray #A59C94
```

Deep Sky Blue carries headings, rules, and bars. Poppy is the accent and link
colour. The rest are for categorical distinction — **they do not encode
good/bad**; do not use Pistachio-as-good and Paprika-as-bad without a legend.

## Repairing the City's PowerPoint template

`Template.pptx` as distributed declares the right theme fonts but pins Calibri,
Corbel, Trebuchet MS, and Times New Roman in its master and 6 of 11 layouts, so
hand-built decks come out off-brand. To fix a copy:

```bash
python scripts/fix_pptx_fonts.py Template.pptx --dry-run
```

Then drop `--dry-run` and add `--include-slides` when repairing a template
rather than a live deck. It backs up first and leaves bullet-glyph fonts alone.

## Known problems in the source material

Carry these forward; do not silently "fix" them in a deliverable.

- The SMFD palette in guidelines 8.1 is unreliable: Silver lists RGB 176/173/191
  beside hex `B0AD8F` (which is 176/173/143), and the printed badge art does not
  match the stated Deep Red `#7E0202` / Gold `#CFD614`. Sample the vector art;
  confirm with Communications before rebuilding SMFD collateral.
- `folHlink` is `#8064A2` in every Office template — Office's default purple,
  with no brand equivalent defined.
- Excel has **no official City template**. What `references/excel.md` describes
  is derived from the Word and PowerPoint themes and has **not** been approved
  by Communications. Say so when you hand over a workbook.
- Guidelines sections 7 (signage) and 9.8–9.9 (website, social) defer to
  separate documents not held here.

## When to send someone to Communications

Standalone compass use, any new template, apparel and thread colours, signage,
outside printers or designers, and anything the guidelines do not cover. The
guidelines say to ask rather than improvise — so do.
