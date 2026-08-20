# Word documents

Built with `officecli`. Read `brand-core.md` first.

## Prefer the real City template

The City ships departmental letterhead as `.dotx` and a report template as
`.docx`, both on the intranet at `http://smc-intranet/index.aspx?page=154`.
When one exists for the job, start from it — it already carries the theme, the
named styles, and the header art.

**officecli cannot open `.dotx`, and renaming it is NOT enough.** A `.dotx`
declares its main part as `wordprocessingml.template.main+xml` inside
`[Content_Types].xml`. Rename the file and Word opens it, sees a template where
a document was promised, and **reports the file as corrupt**. officecli will
edit the mis-typed package quite happily and never warn you.

Convert it properly:

```bash
python scripts/dotx_to_docx.py "COMS Letterhead 2026 Information Technology.dotx" report.docx
officecli view report.docx outline
```

Verify before delivering:

```bash
python -c "import zipfile;print('wordprocessingml.document.main+xml' in zipfile.ZipFile('report.docx').read('[Content_Types].xml').decode())"
```

`officecli validate` passes on the mis-typed file, so it will not catch this.

## The theme these documents carry

```
theme.name          San Marcos Document Theme  /  SM Official Theme
theme.colorScheme   City of San Marcos Official
theme.fontScheme    CSM Official Fonts
major (headings)    Source Sans Pro Semibold
minor (body)        Source Sans Pro
dk2 #005670   lt2 #E4E0DC   accent1 #7FA9AE   accent2 #BA5826
accent3 #A9C47F   accent4 #A2789C   accent5 #F1B434   accent6 #CBC4BC
hlink #BA5826
```

Set it on a fresh document:

```bash
officecli set doc.docx / \
  --prop docDefaults.font="Source Sans Pro" --prop docDefaults.fontSize=11pt
```

## Named styles — the exact specs

These are the real definitions from the City templates. Apply styles by name;
do not format paragraphs directly.

| Style | Font | Size | Colour | Other |
|---|---|---|---|---|
| `Normal` | Source Sans Pro | 11 pt | — | 6 pt before/after, 1× |
| `Heading1` | SS Pro SemiBold | 16 pt | `#005670` | CAPS, 0 pt before/after, keepNext |
| `Heading2` | SS Pro SemiBold | 14 pt | `#7FA9AE` | CAPS, 4 pt after |
| `Heading3` | SS Pro SemiBold | 12 pt bold | `#BA5826` | CAPS, 10 pt before |
| `Heading4` | SS Pro SemiBold | 11 pt | `#7FA9AE` | italic, 10 pt before |
| `Heading5` | SS Pro SemiBold | 11 pt | `#BA5826` | indent 28.8 pt |
| `BigTitle-Cover` | SS Pro SemiBold | 44 pt | `#005670` | CAPS, 0.9× |
| `Cover-Subtitle` | SS Pro SemiBold | 22 pt | `#BA5826` | CAPS |
| `ChapterTitles` | SS Pro SemiBold | 24 pt | white | CAPS, justified, 102 pt before / 48 pt after, indent 28.8 pt |
| `TableHeader` | SS Pro SemiBold | 10 pt bold | white | CAPS, 2 pt before/after |
| `Tablecontent` | Source Sans Pro | 10 pt | — | 0.9× |
| `Hyperlink` | — | — | `#BA5826` | single underline |

Also present: `Bullet1`, `NumericList`, `BulletedList`, `IndentNormaltext`,
`AppendixHeader`, `TableHeader-2`, `TableTextL`, `header1-rightaligned`,
`headerchapter`, `letterhead_rightsmallheader`, `Cover-secondsubtitle`,
`Normal-nopadding-rightaligned`.

`ChapterTitles` is white because it sits on a full-bleed cover image. On white
paper it will vanish — use `BigTitle-Cover` instead.

## Letterhead structure

Page 8.5 × 11 in, **different first page** (`titlePage=true`).
Margins: top 4.76 cm (clears the header art), bottom 3.49, left 2.54, right 1.43.

Branding is **raster art anchored behind text**, not shapes:

| Where | Image | Size | Position |
|---|---|---|---|
| First page | `header.jpg` | 9.6 × 4.2 cm | −2.9 cm from column, behind text |
| Continuation | `logobug_only.jpg` | 2.7 × 4.2 cm | half-compass bug |

Department name uses `letterhead_rightsmallheader` — Source Sans Pro SemiBold,
`#BA5826`, right-aligned.

## Building from scratch

```bash
officecli create report.docx

# Cover
officecli add report.docx /body --type paragraph \
  --prop text="Report Title" --prop style=BigTitle-Cover
officecli add report.docx /body --type paragraph \
  --prop text="Fiscal Year 2026" --prop style=Cover-Subtitle

# Body
officecli add report.docx /body --type paragraph \
  --prop text="Executive Summary" --prop style=Heading1
officecli add report.docx /body --type paragraph \
  --prop text="Lead with the finding, not the background."

# Footer contact line
officecli add report.docx /footer[1] --type paragraph \
  --prop text="1 Civic Center Drive | San Marcos, CA 92069 | 760-744-1050" \
  --prop size=9pt
```

If the styles do not exist yet (a blank document has none of the custom ones),
define them first with `officecli add doc.docx /styles --type style`. Run
`officecli help docx style` for the property names rather than guessing.

## Tables

`add --type table` creates every cell with **one empty paragraph already in it**.
Adding your content makes a second paragraph, so each cell ends up double-height
and any `align`/`spacing` you set on `p[1]` lands on the invisible empty one.
Delete the empties first, then style `p[1]`:

```bash
# for each cell: remove the paragraph whose text is "", keep the content one
officecli get doc.docx '/body/tbl[1]/tr[2]/tc[2]' --depth 1   # inspect before deleting
```

Brand table styling — no grid, hairline row rules, Deep Sky Blue under the
header and the total:

```bash
officecli set doc.docx /body/tbl[1] --prop border.all=none
officecli set doc.docx /body/tbl[1] --prop border.horizontal="single;0.5pt;CBC4BC"
officecli set doc.docx /body/tbl[1] --prop border.vertical=none
officecli set doc.docx /body/tbl[1] --prop border.top=none
officecli set doc.docx /body/tbl[1] --prop border.bottom="single;1.5pt;005670"
officecli set doc.docx /body/tbl[1] --prop width=100%
```

docx accepts only the semicolon form `STYLE;SIZE;COLOR`. Header cells get
`--prop fill=005670` and the `TableHeader` paragraph style; numeric cells get
`--prop align=right`. Give the label column roughly twice the width of the
numeric ones — five equal columns always looks wrong.

## Placing the logo

The logo is raster art. Extract a PNG from `assets/logos.css` — decode the
base64 out of the relevant `--sm-logo-*` custom property — or use the original
`logos.zip`, then:

```bash
officecli add doc.docx '/header[1]' --type image \
  --prop src=logo.png --prop width=3in --prop alt="City of San Marcos"
```

3 in wide, 1 in from the left, baseline 1.5 in from the top is the printed
letterhead spec. Reserve clear space of half the logo height around it.

## Checks before delivering

```bash
officecli validate doc.docx
officecli view doc.docx issues
officecli view doc.docx stats     # confirm Font Usage shows only Source Sans Pro
```

`stats` is the fast brand check — but read it correctly. Its Font Usage counts
fonts named in **style definitions** too, including the complex-script
(`font.cs`) and East Asian (`font.ea`) slots. Several City styles legitimately
name Times New Roman there — `Tablecontent` and `Bullet1` both do — and those
slots never render Latin text. A few Times New Roman hits are therefore normal
and not a violation.

What *is* a violation is a non-brand face in the Latin slot. Check that
directly:

```bash
python -c "import zipfile,re; s=zipfile.ZipFile('doc.docx').read('word/document.xml').decode(); print(sorted(set(re.findall(r'w:ascii=\"([^\"]+)\"',s))))"
```

Anything other than Source Sans Pro / Source Sans Pro SemiBold in that list was
formatted directly instead of by style.

## Gotchas

- **`Report.docx` ships with `trackRevisions=true`.** Every edit records as a
  tracked change. Turn it off unless review is actually wanted:
  `officecli set doc.docx / --prop trackRevisions=false`
- Multi-line text through `--prop text=` needs `\\n`, and `$` needs single
  quotes or the shell eats it.
- Close the document in Word before running officecli against it.
- The City's own print standards cap staff printers at 250 B&W / 100 colour
  pages, and staff printers cannot bleed-print. Anything full-bleed or
  high-volume goes to the Copy Center.
