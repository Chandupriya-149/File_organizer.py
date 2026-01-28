import os
import shutil

# ----------- File Organizer Script -----------

# Path of the folder you want to organize
folder_path = r"C:\Users\thumma\onedrive\desktop"   

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi", ".apk"],
}

# Create folders if not exist
for folder in file_types:
    folder_dir = os.path.join(folder_path, folder)
    os.makedirs(folder_dir, exist_ok=True)

# "Others" folder for unknown files
others_dir = os.path.join(folder_path, "Others")
os.makedirs(others_dir, exist_ok=True)

# Organize files
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # File extension
    ext = os.path.splitext(filename)[1].lower()

    moved = False

    # Check which category the file belongs to
    for category, extensions in file_types.items():
        if ext in extensions:
            shutil.move(file_path, os.path.join(folder_path, category, filename))
            moved = True
            break

    # If file doesn't match any category, move to "Others"
    if not moved:
        shutil.move(file_path, os.path.join(others_dir, filename))

print("✔ File organizing completed successfully!")
