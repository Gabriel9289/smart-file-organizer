#!/usr/bin/env python3
import os
import shutil
import argparse

# -------------------------
# Extension → Folder Mapping
# -------------------------
extension_map = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Video": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Programs": [".exe", ".msi", ".apk"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
}

# Reverse map: extension → folder
ext_to_folder = {ext: folder for folder, exts in extension_map.items() for ext in exts}

# -------------------------
# Functions
# -------------------------
def get_file_extensions(path, items):
    """Return a list of all file extensions in the folder."""
    extensions = []
    for item in items:
        full_path = os.path.join(path, item)
        if os.path.isfile(full_path):
            ext = os.path.splitext(item)[1].lower()
            extensions.append(ext)
    return extensions

def create_folders(path, ext_list, ext_map):
    """Create required folders based on file extensions."""
    folders_created = set()
    for ext in ext_list:
        folder_name = ext_map.get(ext, "Other")
        if folder_name not in folders_created:
            folder_path = os.path.join(path, folder_name)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
                print(f"Created: {folder_name}")
            folders_created.add(folder_name)

def move_files(items, path, ext_map, dry_run=False):
    """Move files into their corresponding folders."""
    for item in items:
        source_path = os.path.join(path, item)
        if not os.path.isfile(source_path):
            continue

        ext = os.path.splitext(item)[1].lower()
        folder_name = ext_map.get(ext, "Other")
        destination_folder = os.path.join(path, folder_name)
        destination_path = os.path.join(destination_folder, item)

        if os.path.exists(destination_path):
            print(f"Skipped (already exists): {item}")
            continue

        if dry_run:
            print(f"[Dry-run] Would move: {item} → {folder_name}")
        else:
            shutil.move(source_path, destination_path)
            print(f"Moved: {item} → {folder_name}")

# -------------------------
# CLI Interface
# -------------------------
def main():
    parser = argparse.ArgumentParser(description="Smart File Organizer: organizes files by type")
    parser.add_argument("path", help="Directory to organize")
    parser.add_argument("--dry-run", action="store_true", help="Simulate actions without moving files")
    args = parser.parse_args()

    path = args.path
    dry_run = args.dry_run

    if not os.path.exists(path) or not os.path.isdir(path):
        print(f"Error: path '{path}' does not exist or is not a directory.")
        return

    items = os.listdir(path)
    ext_list = get_file_extensions(path, items)
    create_folders(path, ext_list, ext_to_folder)
    move_files(items, path, ext_to_folder, dry_run=dry_run)

if __name__ == "__main__":
    main()
