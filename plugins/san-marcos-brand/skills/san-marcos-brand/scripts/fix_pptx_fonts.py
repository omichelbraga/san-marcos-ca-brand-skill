#!/usr/bin/env python3
"""Strip hardcoded fonts from a PowerPoint template so the theme fonts win.

The City's Template.pptx declares the correct theme fonts (Source Sans Pro
Semibold / Source Sans Pro) but its slide master and most of its layouts pin
literal typefaces -- Calibri, Arial, Corbel, Trebuchet MS, Times New Roman --
on top of them. A literal typeface beats the theme, so every deck built from
the template is off-brand until someone restyles it by hand.

This rewrites those literals back to theme references:

    <a:latin typeface="Calibri"/>   ->  <a:latin typeface="+mn-lt"/>
    ...inside a title placeholder   ->  <a:latin typeface="+mj-lt"/>

By default only slideMaster*.xml and slideLayout*.xml are touched -- never the
slides themselves, so nobody's hand-set formatting on a real deck is disturbed.
Add --include-slides when repairing a TEMPLATE, whose sample slides should be
clean too.

    python scripts/fix_pptx_fonts.py Template.pptx --dry-run
    python scripts/fix_pptx_fonts.py Template.pptx --include-slides

Bullet glyph fonts (<a:buFont>, typically Arial or Wingdings) are deliberately
left alone -- those pick a glyph shape, not a typeface for reading.

A .bak copy is written beside the original unless --no-backup. Close the file
in PowerPoint first.
"""

import argparse
import pathlib
import re
import shutil
import zipfile

# Literals to evict. Anything not in this list is left alone -- a deliberately
# chosen decorative face stays put.
BAD_FONTS = {
    "Calibri", "Calibri Light", "Arial", "Corbel",
    "Trebuchet MS", "Times New Roman", "Cambria", "Verdana",
}

# <a:latin|ea|cs typeface="X" .../>
FONT_TAG = re.compile(r'<a:(latin|ea|cs)\s+([^>]*?)typeface="([^"]*)"([^>]*?)/?>')

# A shape block; used to decide major (title) vs minor (everything else).
SP_BLOCK = re.compile(r"<p:sp>.*?</p:sp>", re.S)
TITLE_PH = re.compile(r'<p:ph[^>]*type="(?:ctrTitle|title)"')


def theme_ref(script: str, is_title: bool) -> str:
    """Theme token for a given script slot. cs = complex script, ea = east asian."""
    slot = "mj" if is_title else "mn"
    return f"+{slot}-{'cs' if script == 'cs' else ('ea' if script == 'ea' else 'lt')}"


def patch_region(xml: str, is_title: bool, tally: dict) -> str:
    def sub(m):
        script, pre, face, post = m.group(1), m.group(2), m.group(3), m.group(4)
        if face not in BAD_FONTS:
            return m.group(0)
        tally[face] = tally.get(face, 0) + 1
        ref = theme_ref(script, is_title)
        return f'<a:{script} {pre}typeface="{ref}"{post}/>'
    return FONT_TAG.sub(sub, xml)


def patch_part(xml: str, tally: dict) -> str:
    """Patch a master/layout, using title placeholders to pick major vs minor."""
    out, cursor = [], 0
    for m in SP_BLOCK.finditer(xml):
        out.append(patch_region(xml[cursor:m.start()], False, tally))
        block = m.group(0)
        out.append(patch_region(block, bool(TITLE_PH.search(block)), tally))
        cursor = m.end()
    out.append(patch_region(xml[cursor:], False, tally))
    xml = "".join(out)

    # The master's <p:titleStyle> list sits outside any <p:sp>; it is major.
    def title_style(m):
        return m.group(1) + patch_region(m.group(2), True, tally) + m.group(3)
    return re.sub(r"(<p:titleStyle>)(.*?)(</p:titleStyle>)", title_style, xml, flags=re.S)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("--dry-run", action="store_true",
                    help="report what would change; write nothing")
    ap.add_argument("--include-slides", action="store_true",
                    help="also clean the slides themselves. Off by default so a "
                         "real deck's deliberate formatting survives; turn it ON "
                         "when repairing a TEMPLATE, whose sample slides should "
                         "be clean too.")
    ap.add_argument("--no-backup", action="store_true")
    args = ap.parse_args()

    src = pathlib.Path(args.pptx)
    if not src.exists():
        print(f"not found: {src}")
        return 1

    with zipfile.ZipFile(src) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]

    tally: dict = {}
    patched: dict = {}
    for info, data in items:
        name = info.filename
        prefixes = ["ppt/slideLayouts/slideLayout", "ppt/slideMasters/slideMaster"]
        if args.include_slides:
            prefixes.append("ppt/slides/slide")
        if not name.endswith(".xml") or not any(name.startswith(p) for p in prefixes):
            continue
        before = data.decode("utf-8")
        part_tally: dict = {}
        after = patch_part(before, part_tally)
        if after != before:
            patched[name] = after.encode("utf-8")
            for k, v in part_tally.items():
                tally[k] = tally.get(k, 0) + v
            print(f"  {name.split('/')[-1]:24s} " +
                  ", ".join(f"{k}x{v}" for k, v in sorted(part_tally.items())))

    if not patched:
        print("No hardcoded fonts found in the master or layouts. Nothing to do.")
        return 0

    print(f"\n{sum(tally.values())} replacement(s) across {len(patched)} part(s): "
          + ", ".join(f"{k}={v}" for k, v in sorted(tally.items())))

    if args.dry_run:
        print("\n--dry-run: nothing written.")
        return 0

    if not args.no_backup:
        bak = src.with_suffix(src.suffix + ".bak")
        n = 1
        while bak.exists():
            bak = src.with_suffix(f"{src.suffix}.bak{n}")
            n += 1
        shutil.copy2(src, bak)
        print(f"backup -> {bak.name}")

    # Rewrite the whole package so the zip stays well-formed.
    tmp = src.with_suffix(src.suffix + ".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for info, data in items:
            out.writestr(info, patched.get(info.filename, data))
    tmp.replace(src)
    print(f"wrote {src.name}")
    print("\nOpen it in PowerPoint and confirm titles and body now render in "
          "Source Sans Pro.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
