# Using this with ChatGPT

ChatGPT has no equivalent of a Claude skill folder — nothing there reads
`SKILL.md`. The same content is packaged here in the two forms ChatGPT can
actually consume.

## Custom GPT (recommended)

1. **Create a GPT** — ChatGPT → *Explore GPTs* → *Create*, then open the
   **Configure** tab.
2. **Name it** something like `San Marcos Brand`.
3. **Instructions** — paste the whole of
   [`CUSTOM-GPT-INSTRUCTIONS.md`](CUSTOM-GPT-INSTRUCTIONS.md). It is 6.3 KB,
   inside the 8,000-character limit.
4. **Knowledge** — upload every file in [`knowledge/`](knowledge):

   | File | What it gives the model |
   |---|---|
   | `brand-core.md` | Palette with PMS/CMYK, type ladder, logo rules, voice, contact block |
   | `html-css.md` | Web and print-to-PDF guidance, component list |
   | `word.md` | Named styles with exact specs, letterhead structure, table recipe |
   | `powerpoint.md` | Deck setup, the template's 9-slide structure, colour rules |
   | `excel.md` | Workbook convention (derived, not approved), charts, formats |
   | `sanmarcos.css` | The stylesheet itself, so it can emit real class names |
   | `compass.svg`, `compass-color.svg` | The compass mark as copy-pasteable SVG |

5. **Capabilities** — leave Web Search on if you want it to check the live
   sanmarcosca.gov site. Code Interpreter is useful if you want it to generate
   `.docx` / `.xlsx` files via python-docx / openpyxl.

## Projects

Same thing without publishing a GPT: create a Project, paste the instructions
into the project instructions, attach the `knowledge/` files.

## What does not carry over

- **The logo art.** `logos.css` is a 126 KB base64 file; ChatGPT will not render
  it usefully as knowledge, and it cannot place images into Office files. Keep
  the PNGs to hand and insert them yourself.
- **The scripts.** `fix_pptx_fonts.py` and the others need a real filesystem.
  Clone the repo and run them locally.
- **`officecli` recipes.** The command sequences in `word.md` etc. assume the
  CLI is installed. In ChatGPT they read as reference for what the output should
  look like; ask for python-docx / python-pptx / openpyxl code instead.

ChatGPT is good here for drafting copy in the City voice, producing HTML, and
checking whether something is on-brand. For generating the Office binaries with
the real templates, use the Claude Code plugin.
