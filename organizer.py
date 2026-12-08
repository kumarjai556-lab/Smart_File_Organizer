import hashlib
import shutil
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Archives": [".zip", ".rar", ".7z"],
}

def get_category(ext):
    for category, extensions in FILE_CATEGORIES.items():
        if ext.lower() in extensions:
            return category
    return "Others"

def get_file_hash(file_path):
    """File-oda content fingerprint (MD5 hash) calculate pannum."""
    hasher = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def move_safely(src_file, dest_dir):
    """Same name irundha overwrite aagama rename panni move pannum."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_file = dest_dir / src_file.name
    counter = 1
    while dest_file.exists():
        dest_file = dest_dir / f"{src_file.stem}_{counter}{src_file.suffix}"
        counter += 1
    shutil.move(str(src_file), str(dest_file))

def organize_folder(folder_path):
    moved_count = 0
    dup_count = 0
    seen_hashes = {}

    # Existing Images folder-la irukura photos-oda hash-ayum check pannum
    images_dir = folder_path / "Images"
    if images_dir.exists():
        for existing_file in images_dir.rglob("*"):
            if existing_file.is_file():
                seen_hashes[get_file_hash(existing_file)] = existing_file

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item.suffix)

            if category == "Images":
                file_hash = get_file_hash(item)
                # Duplicate check
                if file_hash in seen_hashes:
                    move_safely(item, folder_path / "Duplicates")
                    dup_count += 1
                    continue
                seen_hashes[file_hash] = item

                mod_time = datetime.fromtimestamp(item.stat().st_mtime)
                dest_dir = folder_path / category / mod_time.strftime("%Y-%m")
            else:
                dest_dir = folder_path / category

            move_safely(item, dest_dir)
            moved_count += 1

    return moved_count, dup_count

# --- GUI Functions ---
def browse_folder():
    selected = filedialog.askdirectory(title="Organize panna vendiya folder select pannunga")
    if selected:
        folder_var.set(selected)

def start_organizing():
    path_str = folder_var.get().strip()
    if not path_str:
        messagebox.showwarning("Warning", "First oru folder select pannunga!")
        return

    target_path = Path(path_str)
    if not target_path.exists():
        messagebox.showerror("Error", "Selected folder kandupidikka mudiyala!")
        return

    moved, dups = organize_folder(target_path)
    messagebox.showinfo(
        "Success",
        f"Done!\n• Organized files: {moved}\n• Duplicate photos moved: {dups}"
    )

# --- GUI Window Setup ---
root = tk.Tk()
root.title("Smart File & Photo Organizer")
root.geometry("420x180")
root.resizable(False, False)

folder_var = tk.StringVar()

tk.Label(root, text="Select Folder to Organize:", font=("Arial", 11, "bold")).pack(pady=(15, 5))

frame = tk.Frame(root)
frame.pack(pady=5, padx=20, fill="x")

tk.Entry(frame, textvariable=folder_var, width=38).pack(side="left", padx=(0, 5))
tk.Button(frame, text="Browse", command=browse_folder).pack(side="right")

tk.Button(
    root,
    text="Organize Files",
    command=start_organizing,
    bg="#2E7D32",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=6,
).pack(pady=20)

root.mainloop()