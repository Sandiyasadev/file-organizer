#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil


# Peta ekstensi -> nama folder tujuan
CATEGORIES: dict[str, set[str]] = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "audio":  {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "docs":   {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".txt", ".md"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".xz"},
    "code":   {".py", ".js", ".ts", ".html", ".css", ".json", ".yaml", ".yml", ".sh"},
}


def pick_category(ext: str) -> str:
    """
    Tentukan folder kategori berdasarkan ekstensi.
    Jika tidak cocok kategori mana pun -> "others".
    """
    ext = ext.lower()
    for folder, exts in CATEGORIES.items():
        if ext in exts:
            return folder
    return "others"


def safe_move(src: Path, dst_dir: Path, dry_run: bool) -> Path:
    """
    Pindahkan file src ke dst_dir.
    Kalau nama file bentrok, tambahkan suffix: "file (1).ext"
    Return: path tujuan final.
    """
    dst_dir.mkdir(parents=True, exist_ok=True)

    dst = dst_dir / src.name
    if dst.exists():
        stem = src.stem
        suffix = src.suffix
        i = 1
        while True:
            candidate = dst_dir / f"{stem} ({i}){suffix}"
            if not candidate.exists():
                dst = candidate
                break
            i += 1

    if dry_run:
        return dst

    # shutil.move bisa handle pindah antar filesystem kalau diperlukan
    shutil.move(str(src), str(dst))
    return dst


def organize(folder: Path, dry_run: bool) -> None:
    if not folder.exists():
        raise FileNotFoundError(f"Folder tidak ditemukan: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Bukan folder: {folder}")

    moved = 0
    skipped = 0

    for item in folder.iterdir():
        # Skip kalau item itu folder
        if item.is_dir():
            skipped += 1
            continue

        # Skip file tersembunyi (opsional; kamu bisa ubah nanti)
        if item.name.startswith("."):
            skipped += 1
            continue

        category = pick_category(item.suffix)
        dst_dir = folder / category

        dst = safe_move(item, dst_dir, dry_run=dry_run)
        action = "DRY-RUN" if dry_run else "MOVED"
        print(f"{action}: {item.name} -> {dst.relative_to(folder)}")
        moved += 1

    print()
    print("Ringkasan")
    print(f"- Diproses: {moved}")
    print(f"- Di-skip : {skipped}")
    print(f"- Mode    : {'dry-run' if dry_run else 'real move'}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rapikan file dalam folder berdasarkan ekstensi (mini project v1)."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        help="Folder target (default: folder saat ini). Contoh: ~/Downloads",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulasi saja, tidak benar-benar memindahkan file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    folder = Path(os.path.expanduser(args.folder)).resolve()
    organize(folder, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
