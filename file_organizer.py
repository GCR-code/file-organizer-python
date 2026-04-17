"""
File Organizer Script
---------------------
Automatically organizes files in a given folder into categories:
Images, Documents, Videos, Music, and Others.

Features:
- Detects file types by extension
- Creates folders automatically
- Prevents overwriting (renames duplicates)
- Skips hidden/system files
- Displays a summary report

Author: Chathil Rajarathna
"""

import os
import shutil

# File categories and their extensions
CATEGORIES = {
    "Images": ['.jpg', '.png', '.jpeg'],
    "Documents": ['.pdf', '.txt', '.docx'],
    "Videos": ['.mp4', '.mkv'],
    "Music": ['.mp3', '.wav']
}


def organize_folder(folder_path):
    """
    Organizes files in the given folder into categorized subfolders.

    Args:
        folder_path (str): Path to the target folder
    """

    # Check if folder exists
    if not os.path.isdir(folder_path):
        print("❌ Invalid folder path!")
        return

    # Initialize file counters
    counts = {category: 0 for category in CATEGORIES}
    counts["Others"] = 0

    # All folder names (including Others)
    all_categories = list(CATEGORIES.keys()) + ["Others"]

    # Create category folders if they don't exist
    for folder in all_categories:
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    # Get only files (ignore directories)
    files = [
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ]

    if not files:
        print("⚠️ No files found to organize.")
        return

    # Process each file
    for file in files:

        # Skip hidden files
        if file.startswith('.'):
            continue

        name, ext = os.path.splitext(file)
        ext = ext.lower()

        source_path = os.path.join(folder_path, file)

        # Default category
        category = "Others"

        # Determine file category
        for key, extensions in CATEGORIES.items():
            if ext in extensions:
                category = key
                break

        try:
            destination = os.path.join(folder_path, category, file)

            # Handle duplicate file names
            counter = 1
            while os.path.exists(destination):
                new_name = f"{name}_{counter}{ext}"
                destination = os.path.join(folder_path, category, new_name)
                counter += 1

            # Move file
            shutil.move(source_path, destination)

            final_name = os.path.basename(destination)
            print(f"[✔] {file} → {final_name} ({category})")

            counts[category] += 1

        except Exception as e:
            print(f"[✖] Failed to move {file}: {e}")

    # Print summary
    print("\n📊 Summary:")
    for key, value in counts.items():
        print(f"{key}: {value}")


def main():
    """Main program loop"""
    while True:
        folder_path = input("\nEnter folder path (or type 'exit' to quit): ").strip()

        if folder_path.lower() == 'exit':
            print("👋 Exiting program.")
            break

        organize_folder(folder_path)


# Entry point
if __name__ == "__main__":
    main()