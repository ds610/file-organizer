# 📁 File Organizer

A simple CLI tool to organize files in a folder by sorting them into subfolders based on file type.

## Usage

```bash
python organizer.py /path/to/folder
```

### Dry run (preview without moving)

```bash
python organizer.py /path/to/folder --dry-run
```

## Categories

| Folder | Extensions |
|--------|------------|
| Images | jpg, jpeg, png, gif, bmp, svg, webp |
| Videos | mp4, mkv, avi, mov, wmv, flv |
| Audio | mp3, wav, flac, aac, ogg |
| Documents | pdf, doc, docx, txt, ppt, xls, md |
| Archives | zip, tar, gz, rar, 7z |
| Code | py, js, ts, html, css, java, cpp, go |
| Executables | exe, msi, sh, bat |
| Fonts | ttf, otf, woff |
| Others | anything else |

## Requirements

No external libraries — pure Python 3.

## Example

```
[MOVED] resume.pdf → Documents/
[MOVED] photo.jpg → Images/
[MOVED] script.py → Code/
[MOVED] archive.zip → Archives/

Done. 4 file(s) moved, 0 skipped.
```
