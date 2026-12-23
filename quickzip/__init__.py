"""quickzip: minimal ZIP archive extraction helpers."""

from __future__ import annotations

import os
import shutil
import zipfile
from pathlib import Path

__version__ = "0.1.1"

__all__ = ["extract_archive", "__version__"]


def extract_archive(
    archive_path: str | os.PathLike[str],
    dest_dir: str | os.PathLike[str],
) -> Path:
    """Extract all entries of a ZIP archive into ``dest_dir``.

    Directory entries are created as directories; regular entries are
    written with their stored contents.
    """
    dest = Path(dest_dir).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as zf:
        for info in zf.infolist():
            target = (dest / info.filename).resolve()
            if not target.is_relative_to(dest):
                raise ValueError(
                    f"archive member {info.filename!r} escapes destination directory"
                )
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)
    return dest
