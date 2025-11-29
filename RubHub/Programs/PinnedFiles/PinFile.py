
from tkinter import filedialog
import json, os

print("Choose the folder to pin...")

pinnedFilesPath = "Menus/PinnedFiles/PinnedFiles.json"

directory = filedialog.askdirectory()
if len(directory) > 0:
    with open(pinnedFilesPath, 'r') as jsonFile:
        files = json.load(jsonFile)
    optionName:str = input("Enter the name that will show in the menu.\n> ")
    option = {
            "name": optionName,
            "action": [
                {
                "OpenFolder": directory
                }
            ]
        }
    files["options"].append(option)
    os.makedirs(os.path.dirname(pinnedFilesPath), exist_ok=True)
    with open(pinnedFilesPath, "w") as file:
        json.dump(files, file, indent=4)
else:
    print("No directory selected...")