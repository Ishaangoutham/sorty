# SORTY

A simple Python script built with the standard `os` module that automatically sorts files in a directory into categorized subfolders based on file type.

## How It Works
1. Creates four folders in the current directory (if they do not exist):
   - `images`
   - `pdfs`
   - `docs`
   - `others`
2. Scans all items in the current directory using `os.listdir()`.
3. Skips folders and skips itself (using `os.path.basename(__file__)`) so the script does not get moved into the `others` folder.
4. Checks each file's extension (case-insensitive) and moves it to the matching folder:
   - **images:** `.png`, `.jpg`, `.jpeg`
   - **docs:** `.docx`, `.xlsx`, `.pptx`
   - **pdfs:** `.pdf`
   - **others:** everything else
5. Checks if a file with the same name already exists in the destination folder. If it does, it prints `<filename> : already exists` and skips it instead of overwriting it.

## Example
**Before:**
```
sorty.py
photo.png
report.pdf
budget.xlsx
notes.txt
```
**After:**
```
sorty.py
images/
  photo.png
pdfs/
  report.pdf
docs/
  budget.xlsx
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
1. Replace if/elif checks with a dictionary for easier category updates
2. Only create folders when at least one matching file is found
3. Skip temporary download files (.crdownload, .part, .tmp) and hidden files
4. Handle duplicate filenames by auto-renaming (e.g., file (1).pdf)
5. Add support for pointing the script at a specific folder (like Downloads)
