#!/usr/bin/env python3
"""
Batch-rename thermal pad / RAM / dip switch photos across MULTIPLE chassis
folders in one go.

For every subfolder found inside the given parent directory, the subfolder
name is treated as the Chassis Serial Number. Inside each subfolder, files
named 1, 2, 3, 4 (any extension) are renamed to:

    1 -> [ChassisSerial]_thermalpad1_cpu.<ext>
    2 -> [ChassisSerial]_thermalpad2_heatsink.<ext>
    3 -> [ChassisSerial]_dipswitches.<ext>
    4 -> [ChassisSerial]_ram.<ext>

Usage:
    python rename_thermal_files.py "C:\\path\\to\\parent_dir"

If no path is given, the current working directory is used as the parent
directory (its immediate subfolders will each be processed).

Add --dry-run to preview renames without actually changing any files.
"""

import os
import sys

RENAME_MAP = {
    "1": "thermalpad1_cpu",
    "2": "thermalpad2_heatsink",
    "3": "dipswitches",
    "4": "ram",
}

def rename_files_in_folder(folder_path: str, dry_run: bool = False):
    chassis_serial = os.path.basename(folder_path.rstrip(os.sep))
    if not chassis_serial:
        return

    renamed_any = False
    for filename in os.listdir(folder_path):
        full_path = os.path.join(folder_path, filename)
        if not os.path.isfile(full_path):
            continue

        name, ext = os.path.splitext(filename)
        if name in RENAME_MAP:
            new_name = f"{chassis_serial}_{RENAME_MAP[name]}{ext}"
            new_path = os.path.join(folder_path, new_name)

            if os.path.exists(new_path):
                print(f"  SKIP: {new_name} already exists.")
                continue

            if dry_run:
                print(f"  [DRY RUN] Would rename: {filename} -> {new_name}")
            else:
                os.rename(full_path, new_path)
                print(f"  Renamed: {filename} -> {new_name}")
            renamed_any = True

    if not renamed_any:
        print("  No matching files (1,2,3,4) found.")


def process_parent_directory(parent_dir: str, dry_run: bool = False):
    parent_dir = os.path.abspath(parent_dir)
    print(f"Scanning parent directory: {parent_dir}\n")

    subfolders = [
        os.path.join(parent_dir, d) for d in sorted(os.listdir(parent_dir))
        if os.path.isdir(os.path.join(parent_dir, d))
    ]

    if not subfolders:
        print("No subfolders found.")
        return

    for folder in subfolders:
        chassis_serial = os.path.basename(folder)
        print(f"Chassis: {chassis_serial}")
        rename_files_in_folder(folder, dry_run=dry_run)
        print()

    print("Done processing all folders.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry_run = "--dry-run" in sys.argv
    parent_directory = args[0] if args else os.getcwd()
    process_parent_directory(parent_directory, dry_run=dry_run)