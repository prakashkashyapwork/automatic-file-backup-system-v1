import os
import shutil

source_folder = "source_files"
backup_folder = "backup_files"

files = os.listdir(source_folder)

for file in files:
    print(file)

    source_path = os.path.join(source_folder, file)
    print(source_path)

    backup_path = os.path.join(backup_folder, file)
    print(backup_path)

    shutil.copy2(source_path,backup_path)
    print(f"Copied: {file}")


print("All files copied Sucessfully......")