import os
import shutil

from exts import *

def deform_loc(loc: str):
    if loc.find("/"):
        return os.path.join(loc)
    else:
        return os.path.join(os.path.expanduser("~"), loc)

loc: str = str(input("Enter: The destination of the folder | the folder's name: "))
dir = deform_loc(loc)

for file_name in os.listdir(dir):
    file_path = os.path.join(dir, file_name)

    if os.path.isfile(file_path):
        ext = os.path.splitext(file_name)[1].lower()

        if ext in exts:
            folder_name = exts[ext]
            folder_path = os.path.join(dir, folder_name)

            if not os.path.isdir(folder_path):
                os.makedirs(folder_path, exist_ok=True)

            dest_path = os.path.join(folder_path, file_name)
            shutil.move(file_path, dest_path)

            print(f"Moved {file_name}")
        else:
            print(f"Skipped {file_name}: Unknown ext")
    else:
        print(f"Skipped {file_name}: Not a file")
