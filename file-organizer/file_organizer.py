import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".md"],
    "Videos": [".mp4", ".mkv"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".tar", ".gz"],
    "Code": [".py", ".sh", ".js", ".html"],
}

def get_category(extension):
    for name, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return name
    return "Others"

def organize(folder):
    folder = Path(folder)
    if not folder.is_dir():
        print(f"Error: {folder} is not a folder")
        return
    moved = 0
    for item in list(folder.iterdir()):
        if not item.is_file() or item.name == Path(__file__).name or item.name.startswith("."):
            continue
        target_dir = folder / get_category(item.suffix)
        target_dir.mkdir(exist_ok=True)
        destination = target_dir / item.name
        if destination.exists():
            print(f"Skipped (already exists): {item.name}")
            continue
        shutil.move(str(item), str(destination))
        print(f"Moved {item.name} -> {target_dir.name}/")
        moved += 1
    print(f"Done. {moved} file(s) moved.")

if __name__ == "__main__":
    organize(sys.argv[1] if len(sys.argv) > 1 else sys.exit("Usage: python3 file_organizer.py <folder>"))
