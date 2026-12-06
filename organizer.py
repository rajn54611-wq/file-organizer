#!/usr/bin/env python3
"""File Organizer: sorts files in a folder into category subfolders."""
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".heic"},
    "Videos": {".mp4", ".mkv", ".webm", ".avi", ".mov", ".3gp", ".flv"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".opus"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".odt", ".ppt", ".pptx",
                  ".xls", ".xlsx", ".csv", ".md"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".xz"},
    "Code": {".py", ".sh", ".js", ".html", ".css", ".json", ".c", ".cpp", ".java"},
    "Apps": {".apk", ".exe", ".deb", ".msi"},
}


def category_for(path):
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Others"


def unique_target(target):
    """Add (1), (2)... if a file with the same name already exists."""
    if not target.exists():
        return target
    i = 1
    while True:
        new = target.with_name(f"{target.stem} ({i}){target.suffix}")
        if not new.exists():
            return new
        i += 1


def organize(folder, dry_run=False):
    moved = {}
    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        cat = category_for(item)
        dest_dir = folder / cat
        target = unique_target(dest_dir / item.name)
        print(f"{'[dry run] ' if dry_run else ''}{item.name} -> {cat}/")
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        moved[cat] = moved.get(cat, 0) + 1
    return moved


def main():
    p = argparse.ArgumentParser(description="Sort files into category folders")
    p.add_argument("folder", nargs="?", default=".", help="folder to organize (default: current)")
    p.add_argument("-n", "--dry-run", action="store_true", help="preview without moving")
    a = p.parse_args()

    folder = Path(a.folder).expanduser().resolve()
    if not folder.is_dir():
        print(f"Error: '{folder}' is not a folder")
        return
    print(f"Organizing: {folder}\n")
    moved = organize(folder, a.dry_run)
    if not moved:
        print("Nothing to organize.")
        return
    print("\nSummary:")
    for cat, n in sorted(moved.items()):
        print(f"  {cat}: {n}")


if __name__ == "__main__":
    main()
