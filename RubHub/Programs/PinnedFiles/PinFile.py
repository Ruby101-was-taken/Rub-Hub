
from tkinter import filedialog
import json, os

print("Choose the folder to pin...")

pinnedFilesPath = "Menus/PinnedFiles"

directory = filedialog.askdirectory()
if len(directory) > 0:
    optionName:str = input("Enter the name that will show in the menu.\n> ")
    option = {
        "format": 1,
        "name": optionName,
        "action": [
            {
            "OpenFolder": directory
            }
        ],
        "index": len(os.listdir(pinnedFilesPath))
    }
    os.makedirs(os.path.dirname(pinnedFilesPath), exist_ok=True)
    with open(f"{pinnedFilesPath}/{optionName}.json", "w") as file:
        json.dump(option, file, indent=4)
else:
    print("No directory selected...")