#!/usr/bin/env python3
"""
Rename files 1, 2, 3, 4 (any extension) in a directory into osensa defined names

Usage:
    python rename_script.py "/path/to/CHASSIS_SERIAL_FOLDER"

If no path is given, the current working directory is used, and the
chassis serial is taken from the current folder's name.
"""

import os
import sys


RENAME_MAP = {
    "1": "thermalpad1_cpu",
    "2": "thermalpad2_heatsink",
    "3": "dipswitches",
    "4": "ram",
}

def rename_files(target_dir: str):
    target_dir = os.path.abspath(target_dir)
    chassis_serial = os.path.basename(target_dir.rstrip(os.sep))

    if not chassis_serial:
        print("Could not determine chassis serial from directory name.")
        return

    print(f"Chassis serial detected: {chassis_serial}")
    print(f"Scanning directory: {target_dir}\n")

    for filename in os.listdir(target_dir):
        full_path = os.path.join(target_dir, filename)
        if not os.path.isfile(full_path):
            continue

        name, ext = os.path.splitext(filename)

        if name in RENAME_MAP:
            new_name = f"{chassis_serial}_{RENAME_MAP[name]}{ext}"
            new_path = os.path.join(target_dir, new_name)

            if os.path.exists(new_path):
                print(f"SKIP: {new_name} already exists.")
                continue

            os.rename(full_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")

    print("\nDone.")


if __name__ == "__main__":
    directory = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    rename_files(directory)