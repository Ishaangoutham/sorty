# SORTY

A lightweight Python script built with the standard `os` module that automatically sorts files in your `Downloads` folder (or any target directory) into categorized subfolders based on file type.

## What's New in v4
- **Preview & confirmation workflow:** Displays all planned file moves first and prompts `(y/n)` before touching the disk—canceling leaves no empty folders behind.
- **Added `video` category:** Supports `.mp4`, `.mov`, `.mkv`, and `.webm` files.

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
   - **video:** `.mp4`, `.mov`, `.mkv`, `.webm`
   - **others:** everything else
5. Queues every planned move (including `_1`, `_2`, etc. duplicate renaming) into a list without modifying the disk.
6. Prints the preview and asks `continue sorting? (y/n):`.
7. Only if you confirm with `y`, creates the matching subfolders using `os.path.dirname()` and `os.makedirs(..., exist_ok=True)`, then moves the files.

## Example
**Before (`~/Downloads`):**
```text
photo.png
photo.png (duplicate)
report.pdf
archive.zip
clip.mp4
notes.txt
movie.part
.hidden_file
```

**Preview output:**
```
photo.png->image/photo.png
photo.png->image/photo_1.png
report.pdf->pdf/report.pdf
archive.zip->zip/archive.zip
clip.mp4->video/clip.mp4
notes.txt->others/notes.txt
continue sorting? (y/n): y
```

**After (`~/Downloads`):**
```
image/
  photo.png
  photo_1.png
pdf/
  report.pdf
zip/
  archive.zip
video/
  clip.mp4
others/
  notes.txt
movie.part
.hidden_file
```
## HOW TO RUN
1. Open a terminal inside your sorty project folder (or pass the full path to sorty.py) and run:  
   ```
   python sorty.py
   ```
2. Review the planned moves printed in the terminal and type y to proceed or n to cancel.

## Changing the Target Folder
By default, sorty.py organizes ~/Downloads. To test on a dummy folder or target a different directory, edit the target line at the top of sorty.py:
```
# Default (~/Downloads)
target = os.path.join(user, "Downloads")

# Nested folder (e.g., ~/Documents/test)
target = os.path.join(user, "Documents", "test")

# Any other folder directly inside your home directory (e.g., ~/Desktop)
target = os.path.join(user, "Desktop")
```

Just pass each subfolder name as a separate argument to os.path.join().

## REQUIREMENTS
1. Python 3
2. No external libraries needed (uses only the built-in `os` module)


## FUTURE IMPROVEMENTS
1. [x] Replace if/elif checks with a dictionary for easier category updates
2. [x] Only create folders when at least one matching file is found
3. [x] Handle duplicate filenames by auto-renaming (e.g., file_1.pdf)
4. [x] Skip temporary download files (.download, .crdownload, .part, .tmp, .temp) and hidden files
5. [x] Add support for pointing the script at a specific folder (like Downloads)
6. [x] Add a preview & confirmation mode before moving files
