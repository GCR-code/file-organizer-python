# 📁 File Organizer

![Python](https://img.shields.io/badge/Python-3.x-blue)

A simple and efficient Python script that automatically sorts files in any folder into neat, categorized subfolders — no manual sorting required.

---

## Features

* **Auto-categorization** — Sorts files into Images, Documents, Videos, Music, and Others
* **Duplicate handling** — Renames files automatically if a name conflict exists (e.g., `report_1.pdf`)
* **Safe operation** — Skips hidden and system files (files starting with `.`)
* **Auto folder creation** — Creates category subfolders if they don't already exist
* **Summary report** — Prints a count of files moved per category after each run

---

## Folder Structure After Running

```
your-folder/
├── Images/
├── Documents/
├── Videos/
├── Music/
└── Others/
```

---

## Supported File Types

| Category  | Extensions              |
| --------- | ----------------------- |
| Images    | `.jpg`, `.jpeg`, `.png` |
| Documents | `.pdf`, `.txt`, `.docx` |
| Videos    | `.mp4`, `.mkv`          |
| Music     | `.mp3`, `.wav`          |
| Others    | Everything else         |

---

## Requirements

* Python 3.x
* No external libraries required (uses `os` and `shutil` from the standard library)

---

## Usage

1. **Clone the repository:**

   ```bash
   git clone https://github.com/gcr-code/file-organizer-python.git
   cd file-organizer-python
   ```

2. **Run the script:**

   ```bash
   python file_organizer.py
   ```

3. **Enter the folder path** when prompted:

   ```
   Enter folder path (or type 'exit' to quit): /Users/yourname/Downloads
   ```

4. **View the results** — the script will print each moved file and a final summary:

   ```
   [✔] photo.jpg → photo.jpg (Images)
   [✔] resume.pdf → resume.pdf (Documents)
   [✔] song.mp3 → song.mp3 (Music)

   Summary:
   Images: 1
   Documents: 1
   Videos: 0
   Music: 1
   Others: 0
   ```

5. Type `exit` to quit the program.

---

## Adding New File Types

To support additional extensions, edit the `CATEGORIES` dictionary at the top of the script:

```python
CATEGORIES = {
    "Images":    ['.jpg', '.png', '.jpeg', '.gif', '.webp'],
    "Documents": ['.pdf', '.txt', '.docx', '.xlsx', '.csv'],
    "Videos":    ['.mp4', '.mkv', '.avi', '.mov'],
    "Music":     ['.mp3', '.wav', '.flac', '.aac']
}
```

---

## Notes

* The script only moves **files** — subfolders inside the target directory are left untouched
* Running the script multiple times on the same folder is safe; duplicates are renamed, not overwritten
* The script organizes files **in place** — it does not copy files to a new location

---

## 👨‍💻 Author

Chathil Rajarathna
