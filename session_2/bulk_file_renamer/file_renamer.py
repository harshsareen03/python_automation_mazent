#!/usr/bin/env python3
"""
bulk_file_renamer.py
Rename multiple files in a folder with a pattern.

Usage examples:
  python bulk_file_renamer.py --path ~/Downloads --prefix image_ --ext .jpg
  python bulk_file_renamer.py --path . --replace " " "_" --start 100
  python bulk_file_renamer.py --path ~/Music --suffix _2025
"""

import argparse
import os
from pathlib import Path

def bulk_rename(path: Path, prefix: str = "", suffix: str = "",
                replace: str = None, with_str: str = None,
                start: int = 1, ext: str = None, dry_run: bool = False):
    """
    Renames files in the given directory according to user options.
    """
    if not path.exists() or not path.is_dir():
        print(f"Error: {path} is not a valid directory")
        return

    files = sorted([f for f in path.iterdir() if f.is_file()])
    counter = start

    for file in files:
        stem, file_ext = file.stem, file.suffix

        # Replace characters in filename if requested
        if replace and with_str is not None:
            stem = stem.replace(replace, with_str)

        # Override extension if user specifies
        if ext:
            file_ext = ext if ext.startswith(".") else "." + ext

        # New filename
        new_name = f"{prefix}{stem}{suffix}{file_ext}"
        new_path = file.parent / new_name

        # Avoid overwriting
        if new_path.exists():
            new_name = f"{prefix}{stem}_{counter}{suffix}{file_ext}"
            new_path = file.parent / new_name

        if dry_run:
            print(f"[DRY RUN] {file.name} -> {new_name}")
        else:
            file.rename(new_path)
            print(f"Renamed: {file.name} -> {new_name}")

        counter += 1


def main():
    parser = argparse.ArgumentParser(description="Bulk File Renamer Tool")
    parser.add_argument("--path", "-p", type=str, default=".", help="Target directory")
    parser.add_argument("--prefix", type=str, default="", help="Prefix to add")
    parser.add_argument("--suffix", type=str, default="", help="Suffix to add")
    parser.add_argument("--replace", type=str, help="String to replace in filename")
    parser.add_argument("--with", dest="with_str", type=str, help="Replacement string")
    parser.add_argument("--start", type=int, default=1, help="Start numbering from this value")
    parser.add_argument("--ext", type=str, help="Change file extension (e.g. .jpg)")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without renaming")

    args = parser.parse_args()

    bulk_rename(
        path=Path(args.path).expanduser().resolve(),
        prefix=args.prefix,
        suffix=args.suffix,
        replace=args.replace,
        with_str=args.with_str,
        start=args.start,
        ext=args.ext,
        dry_run=args.dry_run
    )


if __name__ == "__main__":
    main()
