#!/usr/bin/env python3
"""Build one zip per skill (and one with all of them) for uploading to Claude apps and other tools that
take skills as zip files. Standard library only.

Usage:
  python3 scripts/package_zips.py [--out dist]

Each zip contains the skill's folder at its root (for example rfi-drafting/SKILL.md), which is the layout
skill uploads expect. Output is reproducible: files are added in sorted order with a fixed timestamp.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
STAMP = (2026, 1, 1, 0, 0, 0)
SKIP = {".DS_Store", "__pycache__"}


def add_folder(archive: zipfile.ZipFile, folder: Path, prefix: str) -> None:
    for path in sorted(folder.rglob("*")):
        if path.is_dir() or SKIP & set(path.parts):
            continue
        info = zipfile.ZipInfo(f"{prefix}/{path.relative_to(folder).as_posix()}", STAMP)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = (0o755 if path.suffix in {".py", ".sh"} else 0o644) << 16
        archive.writestr(info, path.read_bytes())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    folders = sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))
    for folder in folders:
        with zipfile.ZipFile(args.out / f"{folder.name}.zip", "w") as archive:
            add_folder(archive, folder, folder.name)
    with zipfile.ZipFile(args.out / "construction-agent-skills-all.zip", "w") as archive:
        for folder in folders:
            add_folder(archive, folder, f"skills/{folder.name}")
    print(f"wrote {len(folders)} skill zips and construction-agent-skills-all.zip to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
