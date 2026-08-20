# Brand Core

The rules every other reference in this skill assumes. Source: City of San
Marcos Brand Identity Guidelines, July 2020, plus the City's 2025/26 Word and
PowerPoint templates where those supersede the PDF.

## Identity

- **Tagline:** *Discover Life's Possibilities* (appears set in the logo lockup)
- **City motto:** *Valley of Discovery*
- **Brand platform** (internal-facing, not public copy): San Marcos is a diverse,
  vibrant community in northern San Diego County uncovering its potential as a
  business and entertainment center while celebrating its natural beauty and
  stronghold as an education hub, in order to create a balanced community for
  everyone who calls it home.

The logo sets a stylized compass rose in place of the second **O** in MARCOS.
Its four coloured quadrants stand for the diversity of the community; the
compass itself nods to the "Valley of Discovery" motto. The tagline's warm
orange ties into the Innovate 78 regional campaign, where orange represents
San Marcos.

## Colour

Print uses PMS/CMYK; screen and web use RGB/hex.

### Primary

| Name | PMS | CMYK | RGB | Hex |
|---|---|---|---|---|
| Deep Sky Blue | 7708 | 100 / 18 / 12 / 59 | 0 / 86 / 112 | `#005670` |
| Poppy | 7584 | 0 / 70 / 100 / 17 | 186 / 88 / 38 | `#BA5826` |

### Secondary

| Name | PMS | CMYK | RGB | Hex |
|---|---|---|---|---|
| Sunset | 143 | 0 / 32 / 87 / 0 | 241 / 180 / 52 | `#F1B434` |
| Coastal Blue | 5493 | 47 / 4 / 16 / 16 | 127 / 169 / 174 | `#7FA9AE` |
| Dusty Violet | 7654 | 34 / 55 / 10 / 4 | 162 / 120 / 156 | `#A2789C` |
| Pistachio | 577 | 35 / 2 / 58 / 0 | 169 / 196 / 127 | `#A9C47F` |
| Warm Gray | Warm Gray 2 | 6 / 7 / 10 / 11 | 203 / 196 / 188 | `#CBC4BC` |

### Tertiary

| Name | PMS | CMYK | RGB | Hex |
|---|---|---|---|---|
| Ocean | 5473 | 86 / 20 / 32 / 51 | 17 / 94 / 103 | `#115E67` |
| Paprika | 7628 | 8 / 93 / 78 / 33 | 158 / 42 / 43 | `#9E2A2B` |
| Rich Gray | Warm Gray 6 | 14 / 19 / 21 / 39 | 165 / 156 / 148 | `#A59C94` |

### How the Office theme maps

Identical across the City's Word and PowerPoint templates — scheme name
"City of San Marcos Official" / "SM OFFICIAL COLOR PALETTE":

```
dk1 #000000   lt1 #FFFFFF   dk2 #005670 (Deep Sky)   lt2 #E4E0DC (shell)
accent1 #7FA9AE Coastal   accent2 #BA5826 Poppy    accent3 #A9C47F Pistachio
accent4 #A2789C Violet    accent5 #F1B434 Sunset   accent6 #CBC4BC Warm Gray
hlink   #BA5826 Poppy     folHlink #8064A2 (Office default purple, off-brand)
```

`lt2 #E4E0DC` is a light warm neutral that does **not** appear in the printed
palette — it is lighter than Warm Gray. Treat it as a surface tint only.

### Using colour well

- Deep Sky Blue does the structural work: headings, rules, table headers,
  footer bars. Poppy is the accent and the link colour.
- Secondary colours give **categorical** separation. They carry no inherent
  meaning. Do not build a good/bad scale out of Pistachio and Paprika unless
  a legend says so.
- Contrast: Deep Sky Blue, Poppy, Dusty Violet, Ocean, and Paprika all clear
  4.5:1 on white and take white text. Sunset, Coastal Blue, Pistachio, and
  Warm Gray do **not** — put dark ink on them, never white.

## Typography

| Face | Where it belongs |
|---|---|
| **Source Sans Pro** | Body copy everywhere — the preferred choice for all City publications |
| **Source Sans Pro Semibold** | Headings, subheads, table headers |
| **Source Serif Pro** | When a serif is wanted; an alternative for body copy, not a default |
| Scala Sans / Scala Sans Small Caps | *Inside the logo lockup only* |
| Nexa | *Inside the logo lockup only* |

Scala Sans and Nexa are licensed faces that will not print correctly unless
purchased and installed. They exist in the logo art, which ships as an image —
you never need to set type in them. If a design seems to call for them, it does
not; use Source Sans Pro.

On the web, "Source Sans 3" is the current release of Source Sans Pro. List both
so a local install matches:

```
"Source Sans 3", "Source Sans Pro", "Segoe UI", system-ui, -apple-system,
"Helvetica Neue", Arial, sans-serif
```

### The heading ladder

Taken from the real named styles in the City Word templates. Reproduce it in
every medium so a Word document and an HTML page look like the same family.

| Level | Size | Colour | Treatment |
|---|---|---|---|
| Cover title | 44 pt | Deep Sky Blue | Semibold, ALL CAPS, 0.9× leading |
| Cover subtitle | 22 pt | Poppy | Semibold, ALL CAPS |
| Chapter title | 24 pt | White | Semibold, CAPS, over full-bleed art |
| H1 | 16 pt | Deep Sky Blue | Semibold, ALL CAPS |
| H2 | 14 pt | Coastal Blue | Semibold, ALL CAPS |
| H3 | 12 pt | Poppy | Bold, ALL CAPS |
| H4 | 11 pt | Coastal Blue | Semibold italic |
| H5 | 11 pt | Poppy | Semibold, indented |
| Body | 11 pt | Black | Regular |
| Table header | 10 pt | White on Deep Sky Blue | Semibold, CAPS |
| Small / footer | 9 pt | — | Regular |

## The logo

### Variants and when each applies

| Variant | Use |
|---|---|
| Full colour | The default. Use it wherever colour is available. |
| Two colour | Only when the process is limited to two spot colours. |
| One colour | Only when limited to a single spot colour. |
| One colour black | Only when black ink is the sole option. |
| Reversed / white | Only against a dark background. |

On vehicles: white vehicle → full colour logo; coloured vehicle → all-white logo.

### Clear space

A margin of **half the logo's height** on all four sides. No text, graphics, or
other logos inside it. The `.sm-logo` class in `assets/sanmarcos.css` applies
this automatically; `.sm-logo--bare` opts out when the parent already reserves
the space.

### Misuse — all forbidden

Recolouring outside the supplied set · stretching or distorting · drop shadows,
outlines, bevels, or any effect · placing anything inside the clear space ·
substituting a font in the wordmark or tagline · the colour logo on a busy
background.

### The compass mark

Using the compass by itself **requires Communications approval**, whatever the
colour. The *one-colour* mark standalone is warm gray or white; the *full-colour*
mark may also be used alone "in some instances" per guidelines 2.10.
The half-compass is a graphic element that may only bleed
off the **left** edge of a layout, aligned to the compass's longest points, and
only in warm gray or white — never mirrored to the right, never cropped at an
arbitrary angle.

Two SVG reproductions ship with this skill, both generated from one shared set
of geometry constants by `scripts/build_compass.py`:

- **`assets/compass.svg`** — one colour. The disc is `fill="currentColor"`, so
  CSS `color:` recolours it, and the star and ring knock out to transparency
  exactly as the source art does, so it composites over any background.
- **`assets/compass-color.svg`** — full colour: Dusty Violet NE, Coastal Blue
  NW, Sunset SW, Pistachio SE, on a Deep Sky Blue disc. Its star and ring are
  **opaque white**, matching how the official colour art is distributed, so it
  needs a light background. On a dark ground use the white one-colour mark.

Geometry was measured off the official art — ring radii sampled directly, star
radii fitted with the ring held fixed, converging at ~3% pixel disagreement
(essentially all anti-aliasing along the perimeter).

**The full-colour SVG uses the documented palette hexes, which the raster art
does not.** Sampling `06_Compass Color.png` gives Deep Sky `#004F6B`, Violet
`#A57BA4`, Coastal `#71ADB7`, Sunset `#FBB040`, Pistachio `#ADD18C` — each a
few points off the published values, with no ICC profile to explain it, which
points to a CMYK-to-RGB conversion done for print. The SVG follows the
*documented* palette so it matches the CSS tokens and the Office theme; the
raster art will therefore look very slightly different side by side. Worth
raising with Communications, but do not "fix" the published values.

## The City seal — do not use it

**The seal is out of scope for our work.** It belongs to the City Clerk's
Office, which is the only body that applies it. Do not put it on a deliverable,
do not go looking for the art, and do not offer it as a design option. If
someone asks for a sealed document, that request goes to the City Clerk — it is
not something we produce.

The seal art is deliberately **not bundled with this skill**.

Background, so you can recognise it and explain the rule:

- Its purpose is to legitimise or validate official documents — reports to
  council or committees, official memos, letters, certificates, proclamations.
  Since the logo arrived, the seal returned to that elevated, restricted role.
- Permission requires the City Clerk, per the San Marcos Municipal Code.
- **The seal and the logo never appear together.**
- It carries "CITY OF SAN MARCOS" around the perimeter; inside, the motto
  "VALLEY OF DISCOVERY" and "INCORPORATED JANUARY 28, 1963 | CHARTERED JULY 4,
  1994", with the Twin Oaks, Mount "P" and Craven Hall, City Hall, and San
  Marcos Creek.

Where a document needs an authority mark, use the **City logo**. That is what
it is for.

## Adjacent brands

- **San Marcos Fire Department** — a special district with its own logo, emblem,
  patch, and typeface. Its badge never pairs with the City compass logo or the
  seal. Palette per guidelines 8.1: Deep Blue `#010438`, Deep Red `#7E0202`,
  Silver `#B0AD8F`, Gold `#CFD614` — **but see the caveat in SKILL.md; these
  values do not match the actual art.**
- **Innovate 78** — the five-city SR-78 corridor collaborative. Used by Economic
  Development; appears alongside the City logo and is always **secondary** to it.
- **EDCO** — contracted trash and recycling.
- **San Diego County Sheriff's Department** — contracted law enforcement, with
  its own brand guidelines.

## Contact block

Current, from the 2025/26 templates:

```
City of San Marcos, California
1 Civic Center Drive | San Marcos, CA 92069 | 760-744-1050
www.sanmarcosca.gov
```

The 2020 PDF's `www.san-marcos.net` is stale everywhere it appears. Staff email
addresses have **not** been confirmed on the new domain — check before putting
one in a template or signature block.

## Voice

Friendly, welcoming, jargon-free, APA style. For public notices specifically the
guidelines call for plain language: reduce jargon, simplify sentence structure,
choose easier words. Practically:

- Lead with the point. A council member should be able to read the first
  sentence aloud.
- One idea per paragraph.
- If the reader must act, say so plainly and give a date — not "as soon as
  practicable".
- Name a person who can help, not a queue.
- Spell out acronyms on first use, or drop them.

## Photography

Observational and spontaneous rather than staged. Show contrast between the
landscape, the architecture, and the people. Reproduce in full colour, monotone,
or black and white. Only use images that are relevant and add value.

**Resolution:** 300 ppi for anything printed (filter-free, effective *and*
actual dpi at or above 300). Digital: 150 ppi medium, 96 ppi low. Never use
photos that are ill-lit, blurry, or grainy.

## Email signature

Locked down by the guidelines. This block, and nothing else:

```
NAME  |  Title
City of San Marcos  |  1 Civic Center Drive, San Marcos CA 92069
T: (760) 744-1050, ext. 0000  |  C: (760) 000-0000
name@sanmarcosca.gov  |  www.sanmarcosca.gov
Discover San Marcos on social media:
Facebook  |  Twitter  |  Instagram  |  LinkedIn  |  YouTube
```

No personal quotes, graphics, backgrounds, logos, social icons, or background
templates. Department-approved links and legal disclosures are permitted.
