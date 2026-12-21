# SORTY

A lightweight Python script built with the standard `os` module that automatically sorts files in your `Downloads` folder (or any target directory) into categorized subfolders based on file type.

## What's New in v3
- **Targets `Downloads` automatically:** Uses `os.path.expanduser("~")` and `os.chdir()` so you can run the script from anywhere.
- **Skips temporary & hidden files:** Ignores dotfiles (like `.gitignore`) and incomplete browser downloads (`.download`, `.crdownload`, `.part`, `.tmp`, `.temp`).

## What's New in v2
- Replaced `if/elif` chains with a **dictionary** for cleaner category management.
- Added **lazy folder creation** — subfolders are only created when a matching file is actually found.
- Added **automatic duplicate renaming** (`file_1.ext`, `file_2.ext`, etc.) instead of skipping existing files.
- Added a **`zip`** category for archive files (`.zip`, `.zipx`, `.z01`, `.z02`).

## How It Works
1. Points the working directory to `~/Downloads` using `os.path.expanduser("~")`, `os.path.join()`, and `os.chdir()`.
2. Scans all items in the target directory using `os.listdir()`.
3. Skips folders, itself (`os.path.basename(__file__)`), hidden files (starting with `.`), and temporary download files (`.download`, `.crdownload`, `.part`, `.tmp`, `.temp`).
4. Checks each file's extension (case-insensitive) against the `files` dictionary:
   - **image:** `.png`, `.jpg`, `.jpeg`
   - **docs:** `.docx`, `.xlsx`, `.pptx`
   - **zip:** `.zip`, `.zipx`, `.z01`, `.z02`
   - **pdf:** `.pdf`
   - **others:** everything else
5. Creates the matching subfolder only when needed using `os.makedirs(..., exist_ok=True)`.
6. Moves the file safely into that folder. If a file with the same name already exists, it appends an incrementing number (`_1`, `_2`, etc.) before the extension instead of overwriting it.

## Example
**Before (`~/Downloads`):**
```text
photo.png
photo.png (duplicate)
report.pdf
archive.zip
notes.txt
movie.part
.hidden_file
```

**After:**
```
image/
  photo.png
  photo_1.png
pdf/
  report.pdf
zip/
  archive.zip
others/
  notes.txt
movie.part
.hidden_file
```
## HOW TO RUN
1. Run the script from anywhere in your terminal 
    (recommended: test on a dummy folder first by temporarily changing "Downloads" in the script):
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
4. [x] Skip temporary download files (.crdownload, .part, .tmp) and hidden files
5. [x] Add support for pointing the script at a specific folder (like Downloads)
6. [ ] Add a --dry-run preview mode
