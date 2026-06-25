# Automatic File Backup System (V1)

## Overview

A Python automation script that copies all files from a source folder to a backup folder while preserving file metadata.

## Features

- Copy all files from a source folder
- Preserve metadata using `shutil.copy2()`
- Process files automatically using loops
- Display copy status in the terminal

## Technologies Used

- Python
- os
- shutil

## Folder Structure

```
automatic-file-backup-system-v1/
│
├── source_files/
├── backup_files/
└── backup.py
```

## Concepts Learned

- File handling
- Directory traversal
- Path management
- File copying
- Loops
- Python automation basics

## Future Improvements

- Timestamped backup folders
- Backup logs (CSV)
- Restore backups
- Skip duplicate backups
- Configurable backup locations