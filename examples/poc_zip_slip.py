"""Demonstrate Zip Slip in quickzip.

A crafted archive member named ``../../escaped.txt`` is written outside the
requested destination directory.
"""

from __future__ import annotations

import tempfile
import zipfile
from pathlib import Path

from quickzip import extract_archive

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    archive = root / "evil.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("../../escaped.txt", "written outside destination")

    dest = root / "a" / "b" / "out"
    escaped = root / "a" / "escaped.txt"

    try:
        extract_archive(archive, dest)
    except ValueError as exc:
        print(f"blocked: {exc}")
    else:
        print(f"escaped file exists: {escaped.exists()}")
        if escaped.exists():
            print(f"contents: {escaped.read_text()!r}")
