#!/usr/bin/env python3
"""Convert a Word .dotx template into a real .docx document.

Renaming the file is NOT enough. A .dotx declares its main part as

    application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml

inside [Content_Types].xml. Word reads that, sees a template where a document
was promised, and reports the file as corrupt. This rewrites the content type
(and the equivalent macro-enabled one) so the package is a genuine document.

    python scripts/dotx_to_docx.py "COMS Letterhead 2026 IT.dotx" report.docx

Run this BEFORE editing with officecli -- officecli itself cannot open .dotx,
and it will happily edit a mis-typed .docx without warning you.
"""

import argparse
import pathlib
import shutil
import sys
import zipfile

SWAPS = [
    ("wordprocessingml.template.main+xml", "wordprocessingml.document.main+xml"),
    ("wordprocessingml.template.macroEnabled.main+xml",
     "wordprocessingml.document.macroEnabled.main+xml"),
]


def convert(src: pathlib.Path, dst: pathlib.Path) -> int:
    if not src.exists():
        print(f"not found: {src}")
        return 1

    with zipfile.ZipFile(src) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]

    changed = False
    out_items = []
    for info, data in items:
        if info.filename == "[Content_Types].xml":
            text = data.decode("utf-8")
            for old, new in SWAPS:
                if old in text:
                    text = text.replace(old, new)
                    changed = True
            data = text.encode("utf-8")
        out_items.append((info, data))

    if not changed:
        print("No template content type found -- copying unchanged.")
        shutil.copy2(src, dst)
        return 0

    tmp = dst.with_suffix(dst.suffix + ".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for info, data in out_items:
            out.writestr(info, data)
    tmp.replace(dst)
    print(f"wrote {dst.name} (main part retyped as a document)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    args = ap.parse_args()
    return convert(pathlib.Path(args.src), pathlib.Path(args.dst))


if __name__ == "__main__":
    raise SystemExit(main())
