''' prompt : I want you to modify the File Organizer Bot script. My target folder is "~/Downloads". I want files older than 30 days moved into an "Old" subfolder, images additionally resized (create thumbnails) and saved in "Images/Thumbnails", and archives automatically extracted into "Archives/<archive_name>/". Keep all other features (dry-run, watch mode). Also add a logging file "organizer.log". Please provide the full modified script and instructions for any extra packages to install.
'''
import argparse
import json
import logging
import shutil
import time
from pathlib import Path
from typing import Dict, List, Optional

# Optional features
try:
    from send2trash import send2trash  # moves removed files to OS trash
    SEND2TRASH_AVAILABLE = True
except Exception:
    SEND2TRASH_AVAILABLE = False

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    WATCHDOG_AVAILABLE = True
except Exception:
    WATCHDOG_AVAILABLE = False

# ----- Default mapping: category -> list of extensions (lowercase, no dot) -----
DEFAULT_MAPPING: Dict[str, List[str]] = {
    "Images": ["jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "heic"],
    "Documents": ["pdf", "doc", "docx", "txt", "odt", "rtf", "md", "ppt", "pptx", "xls", "xlsx", "csv"],
    "Audio": ["mp3", "wav", "flac", "aac", "ogg", "m4a"],
    "Video": ["mp4", "mkv", "mov", "avi", "wmv", "flv", "webm"],
    "Archives": ["zip", "tar", "gz", "bz2", "7z", "rar"],
    "Code": ["py", "js", "java", "c", "cpp", "cs", "rb", "go", "php", "html", "css", "ts", "rs"],
    "Installers": ["exe", "msi", "dmg", "deb", "rpm"],
    "Fonts": ["ttf", "otf", "woff", "woff2"],
    # Files that don't match any extension will be put in "Others"
}

# ---------------------------- Helper functions ----------------------------
def load_mapping_from_json(path: Path) -> Dict[str, List[str]]:
    data = json.loads(path.read_text(encoding="utf8"))
    # normalize: remove leading dots, lowercase
    new_map: Dict[str, List[str]] = {}
    for k, v in data.items():
        if isinstance(v, list):
            new_map[k] = [str(ext).lstrip(".").lower() for ext in v if ext]
    return new_map

def get_category_for_ext(ext: str, mapping: Dict[str, List[str]]) -> str:
    ext = ext.lower().lstrip(".")
    if not ext:
        return "Others"
    for category, exts in mapping.items():
        if ext in exts:
            return category
    return "Others"

def unique_path(dest: Path) -> Path:
    """If dest exists, return a new Path with _1, _2... appended before suffix."""
    if not dest.exists():
        return dest
    parent = dest.parent
    stem = dest.stem
    suffix = dest.suffix
    i = 1
    while True:
        candidate = parent / f"{stem}_{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def is_hidden(p: Path) -> bool:
    return any(part.startswith(".") for part in p.parts)

# ---------------------------- Core logic ----------------------------
def process_file(
    src: Path,
    target_root: Path,
    mapping: Dict[str, List[str]],
    copy: bool = False,
    dry_run: bool = False,
    skip_hidden: bool = True,
    logger: Optional[logging.Logger] = None,
):
    if skip_hidden and (is_hidden(src) or is_hidden(target_root)):
        return

    ext = src.suffix.lstrip(".").lower()
    category = get_category_for_ext(ext, mapping)
    dest_dir = target_root / category
    dest_dir.mkdir(parents=True, exist_ok=True)

    dest = dest_dir / src.name

    # If src already in the correct folder -> skip
    try:
        if src.resolve().parent == dest_dir.resolve():
            if logger:
                logger.debug(f"Skipping (already organized): {src}")
            return
    except Exception:
        pass  # fallback, continue

    dest = unique_path(dest)

    action = "copy" if copy else "move"
    if dry_run:
        print(f"[DRY RUN] {action}: {src} -> {dest}")
        return

    try:
        if copy:
            shutil.copy2(src, dest)
            if logger:
                logger.info(f"Copied: {src} -> {dest}")
        else:
            shutil.move(str(src), str(dest))
            if logger:
                logger.info(f"Moved: {src} -> {dest}")
    except Exception as e:
        if logger:
            logger.error(f"Failed to {action} {src} -> {dest}: {e}")
        else:
            print(f"Error: Failed to {action} {src} -> {dest}: {e}")

def organize_directory(
    root: Path,
    mapping: Dict[str, List[str]],
    recursive: bool = False,
    copy: bool = False,
    dry_run: bool = False,
    skip_hidden: bool = True,
    logger: Optional[logging.Logger] = None,
):
    if recursive:
        iterator = root.rglob("*")
    else:
        iterator = root.iterdir()

    for p in iterator:
        if not p.is_file():
            continue
        # Skip the organizer script itself (helpful if you run it in the same folder)
        try:
            if Path(__file__).resolve() == p.resolve():
                continue
        except Exception:
            pass
        process_file(p, root, mapping, copy, dry_run, skip_hidden, logger)

# ---------------------------- Optional: watch mode ----------------------------
if WATCHDOG_AVAILABLE:
    class _MyHandler(FileSystemEventHandler):
        def __init__(self, root: Path, mapping: Dict[str, List[str]], args_namespace, logger):
            super().__init__()
            self.root = root
            self.mapping = mapping
            self.args = args_namespace
            self.logger = logger

        def on_created(self, event):
            if event.is_directory:
                return
            # slight delay to allow file to finish writing
            time.sleep(0.5)
            p = Path(event.src_path)
            try:
                process_file(p, self.root, self.mapping, copy=self.args.copy, dry_run=self.args.dry_run, skip_hidden=self.args.skip_hidden, logger=self.logger)
            except Exception as e:
                self.logger.error(f"Error processing created file {p}: {e}")

        def on_moved(self, event):
            # when a file is moved into folder
            if event.is_directory:
                return
            time.sleep(0.2)
            p = Path(event.dest)
