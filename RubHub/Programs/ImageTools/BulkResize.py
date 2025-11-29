import os, sys
from PIL import Image
from tkinter import filedialog

print("Choose the folder of all the images you are resizing...")

directory = filedialog.askdirectory()
if len(directory) > 0:
    w = int(input("Width\n>"))
    h = int(input("Height\n>"))
    
    try:
        for file in os.listdir(directory):
            filename = os.fsdecode(file)
            fullFileName = f"{directory}/{filename}"
            try:
                image = Image.open(fullFileName)
                newImage = image.resize((w, h))
                newImage.save(fullFileName)
            except OSError:
                print(f"Issue with {fullFileName}")
    except FileNotFoundError:
        print("Could not find files")
else:
    print("No directory selected...")