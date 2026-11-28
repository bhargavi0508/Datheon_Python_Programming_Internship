
import os
import shutil
from pathlib import Path
from datetime import datetime

# File extension categories
FILE_TYPES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".html", ".css", ".js", ".java", ".cpp"],
    "Audio": [".mp3", ".wav", ".aac"]
}


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(folder_path):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Error: Invalid folder path!")
        return

    moved = 0
    skipped = 0
    errors = 0

    print("\n===== FILE ORGANIZER STARTED =====\n")

    for file_path in folder.iterdir():

        if not file_path.is_file():
            continue

        category = get_category(file_path.suffix)

        destination_folder = folder / category

        try:
            destination_folder.mkdir(exist_ok=True)

            destination_file = get_unique_path(
                destination_folder / file_path.name
            )

            shutil.move(str(file_path), str(destination_file))

            print(f"Moved: {file_path.name} -> {category}")
            moved += 1

        except PermissionError:
            print(f"Permission denied: {file_path.name}")
            errors += 1

        except OSError as error:
            print(f"Error with {file_path.name}: {error}")
            errors += 1

    print("\n===== ORGANIZATION SUMMARY =====")
    print("Files moved:", moved)
    print("Skipped:", skipped)
    print("Errors:", errors)
    print("Completed at:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    print("\nFile organization completed!")


if __name__ == "__main__":

    print("===== AUTOMATED FILE ORGANIZER =====")

    folder_path = input(
        "Enter folder path to organize: "
    ).strip().strip('"')

    organize_files(folder_path)
