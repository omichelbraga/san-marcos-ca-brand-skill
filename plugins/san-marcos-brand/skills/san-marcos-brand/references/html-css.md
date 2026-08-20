# HTML and CSS

For web pages, HTML documents, print-to-PDF deliverables, and email.

Read `brand-core.md` first.

## Start from a template

| Template | Shape |
|---|---|
| `templates/letterhead.html` | Letter — logo, department name, half-compass bleed, footer bar |
| `templates/report.html` | Cover section, body, stat tiles, data table |
| `templates/dashboard.html` | KPI row, CSS bar chart, table, callout |

Copy one and replace the content. They are complete, working documents — not
fragments.

## Wiring it up

```html
<link rel="stylesheet" href="assets/logos.css">     <!-- base64 logo art -->
<link rel="stylesheet" href="assets/sanmarcos.css"> <!-- the design system -->
```

Order matters: `logos.css` defines the `--sm-logo-*` custom properties that
`sanmarcos.css` and the helper classes consume.

**For a file that must travel alone** — email, an upload, an Artifact, an
archive — paste the contents of both files into one `<style>` block. Everything
is self-contained; the only network request is the Google Fonts stylesheet, and
the fallback stack handles its absence.

## Tokens

Never hardcode a hex value. Use the custom properties:

```css
--sm-deep-sky  --sm-poppy  --sm-sunset  --sm-coastal  --sm-violet
--sm-pistachio --sm-warm-gray  --sm-ocean  --sm-paprika  --sm-rich-gray
--sm-white --sm-black --sm-shell --sm-ink

/* semantic — prefer these in components */
--sm-text  --sm-text-muted  --sm-heading  --sm-link  --sm-rule
--sm-surface  --sm-surface-subtle

--sm-font-sans  --sm-font-serif
--sm-size-body --sm-size-small --sm-size-h1/h2/h3 --sm-size-title
--sm-space-1..16  --sm-measure  --sm-radius
```

`h1`–`h6` are already styled to the brand ladder. Write semantic HTML and the
type comes out right; do not restyle headings inline.

## Components

| Class | What it does |
|---|---|
| `.sm-page` | Letter-width page with print margins; positioning context for the compass |
| `.sm-container` | Wider centred wrapper for screen layouts |
| `.sm-grid` | Auto-fitting responsive grid |
| `.sm-stack` | Vertical rhythm between children |
| `.sm-logo` + `--color/--white/--black/--grayscale` | Logo with clear space applied |
| `.sm-logo--bare` | Drops the clear-space margin when the parent reserves it |
| `.sm-smfd-badge` | Fire Department badge |
| `.sm-compass` / `.sm-compass--white` | Standalone compass (needs approval) |
| `.sm-halfcompass` | Half compass bleeding off the left edge |
| `.sm-letterhead`, `.sm-dept` | Letterhead header block, department name in Poppy |
| `.sm-footerbar`, `.sm-sep` | Deep Sky Blue contact bar; Sunset pipe separators |
| `.sm-cover`, `--photo`, `--light`, `__title`, `__subtitle` | Report cover |
| `.sm-card` | Bordered panel with a Deep Sky Blue top rule |
| `.sm-callout` + `--action/--caution/--good` | Attention block |
| `.sm-stat` + `--poppy/--coastal/--sunset/--violet/--pistachio` | KPI tile |
| `.sm-btn` + `--secondary` | Button |
| `.sm-eyebrow` | Small caps Poppy label above a heading |
| `.sm-num` | Right-aligned tabular numerals for table cells |
| `.sm-scroll-x` | Wraps wide content so it scrolls in its own box |
| `.sm-visually-hidden` | Screen-reader-only text |
| `.sm-no-print` | Hidden when printing |

## Rules for this medium

**The logo is decorative markup, not an `<img>`.** Use a `div` with
`role="img"` and an `aria-label`:

```html
<div class="sm-logo sm-logo--color" role="img" aria-label="City of San Marcos"></div>
```

**Two ways to use the compass, and they behave differently.**

- `.sm-compass` / `.sm-halfcompass` are CSS classes backed by **pre-baked data
  URIs** in warm gray and white. Setting `color:` on them does **nothing** —
  a background image has no `currentColor`. Use `.sm-compass--white` /
  `.sm-halfcompass--white` to switch. This is deliberate: warm gray and white
  are the only colours the guidelines approve for a standalone mark.
- `assets/compass.svg` dropped **inline into the markup** is a real SVG whose
  disc is `fill="currentColor"`, so `color:` recolours it and it scales
  losslessly. Use this when an approval covers another colour, or when you need
  a size the raster helpers do not suit.

**The half-compass is decorative.** Give it `aria-hidden="true"` and no label.
It bleeds off the **left** only; `left: 0` plus the `-50%` translate is what
makes exactly half show. Override `top` to move it vertically. It hides itself
below 40 rem — do not "fix" that; on a phone it would sit under body copy.

**Pick the logo variant for the background.** Colour on white or a light tint,
white on Deep Sky Blue or photography. The colour lockup on a busy background
is explicit misuse.

**Tables** get a `<caption>`, `scope` on header cells, and `.sm-num` on numeric
columns. Wrap wide ones in `.sm-scroll-x` — the page body must never scroll
sideways.

**Charts.** Prefer plain CSS bars, as in `dashboard.html`: no library, prints
reliably, and stays readable if the stylesheet fails. If a real charting library
is warranted, feed it the palette in order — Deep Sky, Poppy, Coastal, Violet,
Sunset, Pistachio — and put dark ink on the light four.

## Print and PDF

`sanmarcos.css` carries a `@media print` block that already handles letter size
with 0.75 in margins, `print-color-adjust: exact` so brand colour survives,
`break-after: avoid` on headings, `break-inside: avoid` on tables and cards,
repeating table headers, and appending link destinations after external links.

To produce a PDF, print the page from the browser (Ctrl+P → Save as PDF) with
background graphics enabled. Check that the footer bar and any coloured header
actually render — a print pipeline that drops backgrounds will silently strip
them.

For a printed piece, confirm images are 300 ppi before delivering.

## Accessibility

Non-negotiable for a public-sector deliverable.

- Contrast: white text only on Deep Sky Blue, Poppy, Dusty Violet, Ocean, or
  Paprika. Sunset, Coastal, Pistachio, and Warm Gray need dark ink.
- Colour is never the only signal — pair it with a label, icon, or position.
- Every image carries alt text; decorative art carries `aria-hidden="true"`.
- Focus states are already defined; do not remove the outline.
- Headings descend in order without skipping levels.
- `prefers-reduced-motion` is honoured in the stylesheet.

## Publishing as an Artifact

The design system works inside a published Artifact — Google Fonts is the one
external host permitted by the CSP, and every logo is a data URI, so nothing is
blocked. Inline both stylesheets into a single `<style>` block, and load the
`artifact-design` skill first as its own instructions require.
