import os
import shutil
import argparse
from pathlib import Path

EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".odt", ".md"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".go", ".rs", ".json", ".xml", ".yaml", ".yml"],
    "Executables": [".exe", ".msi", ".sh", ".bat", ".apk"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2"],
}

def get_category(ext):
    for category, extensions in EXTENSION_MAP.items():
        if ext.lower() in extensions:
            return category
    return "Others"

def organize(folder, dry_run=False):
    folder = Path(folder).resolve()
    if not folder.exists():
        print(f"[ERROR] Folder not found: {folder}")
        return

    files = [f for f in folder.iterdir() if f.is_file()]
    if not files:
        print("No files to organize.")
        return

    moved = 0
    skipped = 0

    for file in files:
        ext = file.suffix
        category = get_category(ext)
        dest_dir = folder / category
        dest = dest_dir / file.name

        if dry_run:
            print(f"[DRY RUN] {file.name} → {category}/")
        else:
            dest_dir.mkdir(exist_ok=True)
            if dest.exists():
                print(f"[SKIP] {file.name} already exists in {category}/")
                skipped += 1
                continue
            shutil.move(str(file), str(dest))
            print(f"[MOVED] {file.name} → {category}/")
            moved += 1

    if not dry_run:
        print(f"\nDone. {moved} file(s) moved, {skipped} skipped.")

def main():
    parser = argparse.ArgumentParser(
        description="📁 File Organizer — sorts files in a folder by type"
    )
    parser.add_argument("folder", help="Path to the folder to organize")
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Preview changes without moving anything"
    )
    args = parser.parse_args()
    organize(args.folder, dry_run=args.dry_run)

if __name__ == "__main__":
    main()
