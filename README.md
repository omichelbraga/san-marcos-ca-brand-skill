# City of San Marcos — Brand Skill

An agent skill that produces on-brand City of San Marcos deliverables: HTML/CSS
document systems, Word documents, PowerPoint decks and Excel workbooks. It
carries the official palette, the typographic scale lifted from the City's real
Word styles, the logo art as embedded base64 and SVG, and the layout rules from
the Brand Identity Guidelines.

Works with **Claude Code**, **Claude Desktop / claude.ai**, and **ChatGPT**.
Install instructions for each are below.

---

## What's in it

| | |
|---|---|
| **Palette** | 10 official colours with PMS / CMYK / RGB / hex, plus how the Office theme maps onto them |
| **Typography** | The H1–H5 ladder ported verbatim from the City's Word styles, so Word and HTML output match |
| **Logo art** | Full lockup in colour / white / black / grayscale + the SMFD badge, embedded as base64 — no hosting, works offline |
| **Compass** | Hand-fitted SVG in one-colour and full-colour, ~1.3 KB each, scales and recolours losslessly |
| **CSS system** | Tokens, components, print rules — `sanmarcos.css` |
| **Templates** | Working letterhead, report and dashboard HTML pages |
| **Scripts** | Regenerate assets, repair the City PowerPoint template's fonts, convert `.dotx` → `.docx` |
| **Recipes** | Verified `officecli` command sequences for Word, PowerPoint and Excel |

Everything in the reference files came from something actually breaking during
real builds — the traps documented are ones that were hit, diagnosed and fixed,
not guesses.

---

## Install — Claude Code

This repo is a plugin marketplace. Add it, then install the plugin:

```
/plugin marketplace add omichelbraga/san-marcos-ca-brand-skill
/plugin install san-marcos-brand@san-marcos-ca
```

Restart Claude Code. Invoke with `/san-marcos-brand`, or just ask for City work
and it will load on its own.

To update later:

```
/plugin marketplace update san-marcos-ca
```

## Install — Claude Desktop / claude.ai

Skills are uploaded as a folder or zip in **Settings → Capabilities → Skills**.

```bash
git clone https://github.com/omichelbraga/san-marcos-ca-brand-skill.git
cd san-marcos-ca-brand-skill/plugins/san-marcos-brand/skills
zip -r san-marcos-brand.zip san-marcos-brand
```

Upload `san-marcos-brand.zip`.

## Install — manual (any Claude Code install, no marketplace)

```bash
git clone https://github.com/omichelbraga/san-marcos-ca-brand-skill.git
cp -r san-marcos-ca-brand-skill/plugins/san-marcos-brand/skills/san-marcos-brand \
      ~/.claude/skills/
```

## Install — ChatGPT

ChatGPT has no equivalent of a skill folder, so the same content ships in two
forms it *can* consume. See [`chatgpt/README.md`](chatgpt/README.md).

- **Custom GPT** — paste [`chatgpt/CUSTOM-GPT-INSTRUCTIONS.md`](chatgpt/CUSTOM-GPT-INSTRUCTIONS.md)
  into the Instructions box, upload the files in `chatgpt/knowledge/` as Knowledge.
- **Projects** — same instructions text, same files attached to the project.

## Other coding agents

[`AGENTS.md`](AGENTS.md) at the repo root is read by OpenAI Codex and several
other agent tools. Clone the repo into your workspace and they will pick it up.

---

## The one thing to read first

The City's own `Template.pptx` is **off-brand out of the box** — its theme
declares Source Sans Pro correctly, but the slide master and 6 of 11 layouts pin
Calibri, Corbel, Trebuchet MS and Times New Roman on top. A literal typeface
beats the theme, so every deck built from it is wrong until someone restyles it.

Repair a copy:

```bash
python scripts/fix_pptx_fonts.py Template.pptx --dry-run
python scripts/fix_pptx_fonts.py Template.pptx --include-slides
```

Verified on the real template: 52 replacements across 9 parts, schema-valid
afterwards, bullet-glyph fonts left alone.

---

## Known problems in the source material

Carried forward deliberately rather than silently "fixed":

- **The 2020 PDF's web domain is dead.** It says `www.san-marcos.net`
  throughout; the current domain is `www.sanmarcosca.gov`.
- **The SMFD palette in guidelines 8.1 is unreliable.** Silver lists
  RGB 176/173/191 beside hex `B0AD8F` (which is 176/173/143), and the printed
  badge art does not match the stated Deep Red / Gold values.
- **The full-colour compass raster art is off-palette.** Sampling it gives Deep
  Sky `#004F6B`, Violet `#A57BA4`, Coastal `#71ADB7`, Sunset `#FBB040`,
  Pistachio `#ADD18C` — a few points off the published values each, with no ICC
  profile to explain it. The SVG follows the *documented* palette so it matches
  the CSS tokens and the Office theme.
- **`folHlink` is `#8064A2`** in every Office template — Office's default purple,
  with no brand equivalent defined.
- **Excel has no official City template.** The convention in `references/excel.md`
  is derived from the Word and PowerPoint themes and has **not** been approved by
  Communications. Say so when handing over a workbook.

---

## Licence and ownership

The code, documentation, CSS and templates are MIT licensed — see
[LICENSE](LICENSE).

**The City of San Marcos logo art, the compass mark, the SMFD badge and the City
seal are not.** They are the property of the City of San Marcos and are included
here for use in producing official City materials. They are not covered by the
MIT licence and are not free to reuse. Use of the City logo, and any use of the
compass on its own, requires approval from the City's Office of Communications.
The City seal is controlled separately by the City Clerk's Office and is
deliberately **not** included in this repository.

This is a personal project by a City employee. It is not an official publication
of the City of San Marcos.
