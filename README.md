# File Organizer

A Python tool that sorts a messy folder into category folders like Images, Videos, and Documents. No extra packages needed.

## Features
- Sorts files by type into Images, Videos, Audio, Documents, Archives, Code, Apps, and Others
- Dry-run mode to preview changes before moving anything
- Never overwrites files (duplicates become `name (1).ext`)
- Skips hidden files and existing folders
- Prints a summary of what was moved

## Install
```
git clone https://github.com/rajn54611-wq/file-organizer.git
cd file-organizer
```

## Usage

Preview first (nothing is moved):
```
python organizer.py -n ~/storage/downloads
```

Organize for real:
```
python organizer.py ~/storage/downloads
```

Organize the current folder:
```
python organizer.py
```

On Termux, run `termux-setup-storage` first so the script can reach your phone's folders.

## Categories
| Folder | File types |
|---|---|
| Images | jpg, png, gif, webp, svg, heic |
| Videos | mp4, mkv, webm, avi, mov, 3gp |
| Audio | mp3, wav, m4a, flac, aac, ogg |
| Documents | pdf, docx, txt, xlsx, pptx, csv |
| Archives | zip, rar, 7z, tar, gz |
| Code | py, sh, js, html, css, json |
| Apps | apk, exe, deb, msi |
| Others | everything else |

## Customize
Edit the `CATEGORIES` dictionary at the top of `organizer.py` to add file types or new folders.

## Note
Files are moved, not copied. Use `-n` first to be safe.

## License
MIT
