# File Organizer 🗂️

A tiny, command-line Python script that organizes files in a given directory by moving them into category folders (`images`, `documents`, `videos`) based on file extensions.

---

## 🔧 Features

- Moves files found in the provided directory into categorized folders.
- Creates target folders (`images`, `documents`, `videos`) if they don't already exist.
- Prints a summary of how many files were moved per category.

## ⚙️ Requirements

- Python 3.x

## ▶️ Usage

1. Open a terminal in the project folder.
2. Run the script:

```bash
python main.py
```

3. When prompted, enter the path to the directory you want to organize.

Example:

```
Enter the path: /home/user/Downloads
```

The script will move matching files into new folders inside the directory you provided.

## 📂 Supported file extensions (as implemented)

- Images: `.jpg`, `.png`, `.jpeg`
- Documents: `.pdf`, `.docx`, `.txt`
- Videos: `.mp4`, `.avi`

> ⚠️ Important: The script uses `shutil.move` and will move (not copy) files. Make sure you have backups or test on a sample folder if you want to avoid accidental data loss.

## 🐞 Known issues & notes


- The script currently only scans the top-level files in the given directory (no recursion into subdirectories).
- No dry-run option or undo; consider adding safety features for production use.

## 💡 Suggested improvements

- Accept the target folder path as a command-line argument (use `argparse`).
- Add recursive scanning and a `--dry-run` option.
- Allow a configurable mapping of extensions to categories.
- Add unit tests and logging.

## 🤝 Contributing

Contributions and improvements are welcome. Please open an issue or create a pull request with changes.

## 📄 License

This project is provided as-is. Use freely and modify as desired.
