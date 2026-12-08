# Smart File & Photo Organizer

A Python desktop application built with **Tkinter** that automatically organizes cluttered folders by file type, sorts images into `YYYY-MM` folders, and detects exact duplicate photos using **MD5 hashing**.

## Features
- **Auto Categorization:** Sorts files into `Images`, `Documents`, `Videos`, `Archives`, and `Others`.
- **Date-Based Photo Sorting:** Organizes photos into `YYYY-MM` sub-folders based on modification date.
- **Duplicate Detector:** Uses `hashlib` (MD5) to detect exact duplicate photos and safely moves them to a `Duplicates` folder.
- **Safe File Handling:** Automatically renames files if a duplicate filename already exists to prevent overwriting.
- **Simple Desktop GUI:** Built with Python's built-in `tkinter` library for one-click folder selection and organization.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** `tkinter`, `os`, `shutil`, `pathlib`, `hashlib`, `datetime`

## How to Run
1. Ensure Python 3.x is installed on your system.
2. Run the script:
   ```bash
   python organizer.py
   ```
3. Click **Browse** to choose a target folder and click **Organize Files**.