# Excel workbooks

> **This convention is derived, not approved.** The City has no official Excel
> template and the Brand Identity Guidelines say nothing about spreadsheets.
> What follows is extrapolated from the Word and PowerPoint themes so a workbook
> sits alongside the rest of the family. **Say this when you hand one over**, and
> send it to Communications if it will be seen outside the department.

Built with `officecli`. Read `brand-core.md` first.

## The convention

| Element | Spec |
|---|---|
| Body cells | Source Sans Pro 11 pt, black |
| Header row | Source Sans Pro Semibold 10 pt, **white on Deep Sky Blue `005670`**, CAPS, frozen |
| Banded rows | `#E4E0DC` at ~45%, or plain white — pick one and hold it |
| Grid lines | Off. Use a bottom border in Warm Gray `CBC4BC` instead |
| Total row | Top border 2 pt Deep Sky Blue, Semibold |
| Sheet tabs | Deep Sky Blue for data, Poppy for inputs, Warm Gray for reference |
| Numbers | Right-aligned, thousands separators, consistent decimals |
| Negative values | Parentheses, Paprika `9E2A2B` — not bare red |
| Hyperlinks | Poppy `BA5826` |
| Input cells | `#E4E0DC` fill so users can see what they may edit |

The header row mirrors the `TableHeader` Word style exactly — that is the point
of the convention.

## Building one

```bash
officecli create tracker.xlsx

# Header row
officecli set tracker.xlsx /Sheet1/A1 --prop value="CATEGORY" \
  --prop bold=true --prop color=FFFFFF --prop fill=005670 \
  --prop font="Source Sans Pro Semibold" --prop size=10
officecli set tracker.xlsx /Sheet1/B1 --prop value="RECEIVED" \
  --prop bold=true --prop color=FFFFFF --prop fill=005670 \
  --prop font="Source Sans Pro Semibold" --prop size=10 --prop align=right

# Data
officecli set tracker.xlsx /Sheet1/A2 --prop value="Streets & sidewalks"
officecli set tracker.xlsx /Sheet1/B2 --prop value=418 --prop format="#,##0"

# Freeze the header
officecli set tracker.xlsx /Sheet1 --prop freeze=A2
```

**Hiding gridlines needs a raw edit.** `officecli` exposes `gridlines` as
get-only; `set ... --prop gridlines=false` is *accepted and reads back from
officecli's own model* but never reaches the file — it writes no `<sheetView>`
at all. Do it this way instead, **after** setting `freeze`, because `freeze` is
what creates the `<sheetView>` you are about to modify:

```bash
officecli set tracker.xlsx /Sheet1 --prop freeze=A2
officecli raw-set tracker.xlsx xl/worksheets/sheet1.xml \
  --xpath "/*[local-name()='worksheet']/*[local-name()='sheetViews']/*[local-name()='sheetView']" \
  --action setattr --xml 'showGridLines=0'
officecli close tracker.xlsx
officecli validate tracker.xlsx
```

Three traps, all of which produce a broken file if you get them wrong:

- **Do not `insertbefore` a new `<sheetViews>`.** If `freeze` already made one
  you end up with two, and the file fails schema validation. Modify the existing
  element with `setattr`.
- **`setattr` takes `name=value`, unquoted.** `--xml 'showGridLines="0"'` writes
  the literal quotes into the attribute and fails validation.
- **officecli's XPath does not resolve `//x:sheetView`.** Use the full
  `/*[local-name()='...']/...` form shown above.

Run `officecli validate` afterwards every time — it catches all three.

Run `officecli help xlsx cell` and `officecli help xlsx sheet` for exact property
names rather than guessing — the schema is authoritative.

## Charts

Series colours in palette order: Deep Sky `005670`, Poppy `BA5826`, Coastal
`7FA9AE`, Dusty Violet `A2789C`, Sunset `F1B434`, Pistachio `A9C47F`.

```bash
officecli add tracker.xlsx /Sheet1 --type chart \
  --prop chartType=column \
  --prop dataRange="'Q3 Volumes'!B7:B12" \
  --prop categories="'Q3 Volumes'!A7:A12" \
  --prop anchor=H6:N20 --prop title="Tickets received by category" --prop legend=none
officecli set tracker.xlsx '/Q3 Volumes/chart[1]/series[1]' \
  --prop name="Received" --prop color=005670
```

**`data` is not a range.** It takes an inline series spec (`"Sales:10,20,30"`).
The property that sources a chart from cells is **`dataRange`**, with
`categories` for the labels. Quote a sheet name containing spaces:
`"'Q3 Volumes'!B7:B12"`.

Set the series colour on the **series**, not the chart —
`set /Sheet/chart[1] --prop series1.color=...` reports success but is silently
dropped; `set /Sheet/chart[1]/series[1] --prop color=...` applies. Check the
`(applied: ...)` list officecli echoes back.

- One idea per chart. Title it with the finding, not the dimension —
  "Requests fell 12% after the portal launch" beats "Requests by month".
- Drop the legend when there is one series.
- Start bar axes at zero.
- Do not colour-code good/bad with Pistachio and Paprika unless a legend says
  so — these are categorical brand colours, not a semantic scale.

## The logo, and the header band

A branded workbook opens with the mark, not with column headers. Reserve rows
1–4 for a title band and start the table at row 6.

```bash
# extract the lockup from the skill's embedded art
python -c "import re,base64,pathlib; css=pathlib.Path(r'assets/logos.css').read_text(encoding='utf-8'); \
pathlib.Path('logo.png').write_bytes(base64.b64decode(re.search(r\"--sm-logo-color: url\('data:image/png;base64,([^']+)'\)\",css).group(1)))"

officecli add book.xlsx /Sheet1 --type image \
  --prop src=logo.png --prop anchor=A1:B4 --prop alt="City of San Marcos"
```

Put the title text **beside** the logo, not under it — a picture anchored over
A1:B4 sits on top of anything in A2 and the two collide. With the logo in A:B,
start the title block at **D2**:

- `D2` — document title, Source Sans Pro Semibold 16 pt, Deep Sky Blue
- `D3` — department | period, Source Sans Pro 10 pt, muted
- `D4` — source and extract date, 9 pt, muted

Plan the layout before writing cells. Inserting rows afterwards to make room
does not reliably push a populated table down — rebuild instead.

## Conditional formatting

Use the palette, and keep the direction obvious:

```bash
officecli add tracker.xlsx /Sheet1 --type CF --prop range=B2:B6 \
  --prop type=databar --prop color=005670
```

For a diverging scale, Ocean `115E67` → white → Paprika `9E2A2B` reads
correctly and stays in the family. Avoid the default Excel red/green — it fails
for colour-blind readers and is off-brand.

## Practical rules

- **One table per sheet.** Multiple tables side by side break sorting, filtering,
  and every pivot built on them later.
- **Never merge cells in a data range.** It breaks sort, filter, and pivots.
  Centre across selection if the look is needed.
- Header text in row 1, data from row 2 — no title banner above the header.
- Name the sheet something meaningful; `Sheet1` in a delivered workbook reads as
  unfinished.
- Put the source and refresh date in a corner cell or a `Notes` sheet.
- Formats a reader will meet: `#,##0` counts, `#,##0.0` rates, `0.0%`
  percentages, `$#,##0` money, `yyyy-mm-dd` dates.

## Checks before delivering

```bash
officecli validate tracker.xlsx
officecli view tracker.xlsx issues
officecli view tracker.xlsx stats
```

Then confirm by eye: header row frozen, gridlines off, numbers right-aligned
with consistent decimals, no merged cells in data, every sheet named.
