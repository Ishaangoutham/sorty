# SORTY

A lightweight Python script built with the standard `os` module that automatically sorts files in a directory into categorized subfolders based on file type.

## What's New in v2
- Replaced `if/elif` chains with a **dictionary** for cleaner category management.
- Added **lazy folder creation** — subfolders are only created when a matching file is actually found.
- Added **automatic duplicate renaming** (`file_1.ext`, `file_2.ext`, etc.) instead of skipping existing files.
- Added a **`zip`** category for archive files (`.zip`, `.zipx`, `.z01`, `.z02`).

## How It Works
1. Scans all items in the current directory using `os.listdir()`.
2. Skips folders and skips itself (using `os.path.basename(__file__)`) so the script does not get moved into `others/`.
3. Checks each file's extension (case-insensitive) against the `files` dictionary:
   - **image:** `.png`, `.jpg`, `.jpeg`
   - **docs:** `.docx`, `.xlsx`, `.pptx`
   - **zip:** `.zip`, `.zipx`, `.z01`, `.z02`
   - **pdf:** `.pdf`
   - **others:** everything else
4. Creates the matching subfolder only when needed using `os.makedirs(..., exist_ok=True)`.
5. Moves the file safely into that folder. If a file with the same name already exists, it appends an incrementing number (`_1`, `_2`, etc.) before the extension instead of overwriting it.

## Example
**Before:**
```text
sorty.py
photo.png
photo.png (duplicate)
report.pdf
archive.zip
notes.txt
```

**After:**
```
sorty.py
image/
  photo.png
  photo_1.png
pdf/
  report.pdf
zip/
  archive.zip
others/
  notes.txt
```
## HOW TO RUN
1. Place the Python script inside the folder you want to organize
   (recommended: test on a dummy folder with sample files first).
2. Open a terminal in that folder and run:
   ```
   python sorty.py
   ```
## REQUIREMENTS
1. Python 3
2. No external libraries needed (uses only the built-in `os` module)


## FUTURE IMPROVEMENTS
1. [x] Replace if/elif checks with a dictionary for easier category updates
2. [x] Only create folders when at least one matching file is found
3. [x] Handle duplicate filenames by auto-renaming (e.g., file_1.pdf)
4. [ ] Skip temporary download files (.crdownload, .part, .tmp) and hidden files
5. [ ] Add support for pointing the script at a specific folder (like Downloads)
6. [ ] Add a --dry-run preview mode
