# Smart File Organizer

A Python script that automatically organizes files in a folder into categorized subfolders based on file type or extension. Ideal for keeping your Downloads or working directories clean and structured.

---

## Features

- Automatically categorizes files into folders:
  - **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`
  - **Documents**: `.pdf`, `.doc`, `.docx`, `.txt`, `.xlsx`, `.pptx`, `.csv`
  - **Video**: `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv`
  - **Audio**: `.mp3`, `.wav`, `.flac`, `.aac`
  - **Programs**: `.exe`, `.msi`, `.apk`
  - **Archives**: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
  - **Other**: any files not matching above extensions
- Creates folders automatically if they don’t exist
- Safe file handling:
  - Skips folders
  - Prevents overwriting existing files
- Dry-run mode for testing without moving files
- CLI interface for easy usage

---

## Installation

1. Clone this repository:

```bash
git clone <your_repo_url>
cd smart-file-organizer
