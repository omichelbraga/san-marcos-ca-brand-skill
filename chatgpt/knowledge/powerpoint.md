# PowerPoint decks

Built with `officecli`. Read `brand-core.md` first.

## Read this before using the City template

`Template.pptx` as distributed is **off-brand out of the box**. Its theme
correctly declares Source Sans Pro Semibold / Source Sans Pro, but the slide
master and 6 of its 11 layouts pin literal typefaces on top:

```
Calibri x24   Corbel x6   Times New Roman x12   Trebuchet MS x1
```

A literal typeface beats the theme, so title and body placeholders resolve to
**Calibri** and slide numbers to **Trebuchet MS**. Every deck built by hand from
this template is wrong until someone restyles it.

Repair a copy before using it:

```bash
python scripts/fix_pptx_fonts.py Template.pptx --dry-run
python scripts/fix_pptx_fonts.py Template.pptx --include-slides
```

It rewrites the literals to theme references (`+mj-lt` inside title
placeholders, `+mn-lt` elsewhere), backs the file up first, and leaves bullet
glyph fonts (`<a:buFont>`, usually Arial) alone — those pick a glyph shape, not
a reading typeface. Verified on the real template: 52 replacements across 9
parts, `officecli validate` clean afterwards.

Do **not** reproduce the Calibri behaviour for consistency with hand-built
decks. Generate correct decks and fix the template.

## Use the template's structure, don't strip it

`Template.pptx` is a **9-slide system**, not a starting blank. Each slide is a
type: 1 cover art, 2 title, 3 section divider, 4 second divider, 5 title+bullets,
6-7 title-only content, 8 photo section, 9 title+chart. Fill those slides in
place. Deleting them throws away the City photography, the compass watermark and
the branded title bars, and what you rebuild by hand will not match.

Two traps when filling them:

- **`--prop title=` is add-only.** On an existing slide `set ... --prop title=`
  is rejected. Add a title placeholder instead:
  `add --type placeholder --prop phType=title --prop text="..."`.
- **A title placeholder only inherits sensible geometry from a layout that
  defines one.** Slides 6 and 7 ship on `1_Title Only`, where an added title
  lands at the top edge and the layout's own "Click to edit Master title style"
  prompt still shows through. Set `--prop layout="Title and Content"` first,
  then add the placeholder.

Slide 1 is intentionally untitled cover art, so `Slides without title: 1` in
`stats` is expected for this template.

## Deck setup

16:9, 960 × 540 pt. The theme is the same "SM OFFICIAL COLOR PALETTE" as the
Word templates; the font scheme is named "SM Source Sans Pro theme fonts".

```bash
officecli create deck.pptx
officecli set deck.pptx / --prop defaultFont="Source Sans Pro"
```

Clear the inherited metadata if you started from `Template.pptx` — it still
carries `title="Marketing to an Audience of One"` and `author="Pete Clarno"`
from an unrelated 2017 file:

```bash
officecli set deck.pptx / --prop title="Your Deck Title" --prop author="City of San Marcos"
```

## Slide patterns

**Title slide** — Deep Sky Blue ground, white logo, title in white caps,
subtitle in Sunset.

```bash
officecli add deck.pptx / --type slide --prop background=005670
officecli add deck.pptx '/slide[1]' --type shape \
  --prop text="Presentation Title" --prop x=1in --prop y=2.4in \
  --prop size=40 --prop bold=true --prop color=FFFFFF --prop font="Source Sans Pro Semibold"
officecli add deck.pptx '/slide[1]' --type shape \
  --prop text="DEPARTMENT  |  MONTH YYYY" --prop x=1in --prop y=3.4in \
  --prop size=18 --prop color=F1B434 --prop font="Source Sans Pro"
```

**Content slide** — white ground, Deep Sky Blue title, black body.

```bash
officecli add deck.pptx / --type slide --prop title="Page Title Here"
officecli set deck.pptx '/slide[2]/shape[1]' \
  --prop color=005670 --prop font="Source Sans Pro Semibold" --prop size=32
```

**Section divider** — a solid secondary colour with white type. Rotate through
Coastal, Poppy, Violet, Ocean so consecutive sections read as different.

## Colour on slides

| Element | Colour |
|---|---|
| Title on white | Deep Sky Blue `005670` |
| Title on colour | White |
| Body text | Black or `#1A1A1A` |
| Accent, emphasis, links | Poppy `BA5826` |
| Section dividers | Coastal, Poppy, Violet, Ocean |
| Chart series, in order | Deep Sky, Poppy, Coastal, Violet, Sunset, Pistachio |

White text needs Deep Sky Blue, Poppy, Dusty Violet, Ocean, or Paprika behind
it. On Sunset, Coastal, Pistachio, or Warm Gray use dark text.

## The logo on slides

Place the full-colour lockup on light slides, the white lockup on dark ones.
Extract a PNG from `assets/logos.css` or `logos.zip`, then:

```bash
officecli add deck.pptx '/slide[1]' --type picture \
  --prop src=logo-white.png --prop x=0.6in --prop y=0.5in --prop width=2.5in \
  --prop alt="City of San Marcos"
```

Clear space is half the logo height — at 2.5 in wide the lockup is about
0.49 in tall, so keep roughly 0.25 in clear on every side.

Do not put the logo on every slide. Title slide and closing slide is the norm;
a small mark in a corner of content slides is acceptable if it stays outside
the content area and respects clear space.

## Checks before delivering

```bash
officecli validate deck.pptx
officecli view deck.pptx stats     # Font usage must be Source Sans Pro / +mn-lt only
officecli view deck.pptx outline   # every slide should have a title
```

`Slides without title` in `stats` is an accessibility problem, not a cosmetic
one — screen readers use the title placeholder to announce the slide. Give every
slide a title, and hide it off-canvas only if the design truly cannot show it.

Add alt text to every picture: `--prop alt="..."`. `Pictures without alt text`
in `stats` must read 0.
