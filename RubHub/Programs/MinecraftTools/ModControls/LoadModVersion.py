import os, shutil, time



modFolder = "C:/Users/ruby_/AppData/Roaming/.minecraft/mods"
versionFolder = f"{os.path.dirname(os.path.realpath(__file__))}"

try:
    os.makedirs(modFolder)
except:
    pass
try:
    os.makedirs(f"{versionFolder}/Versions")
except:
    pass

ans = input("1: Create Mod Version From Current\n2: Load Mod Version\n3: Update Mod Version\n> ")

try:
    ans = int(ans)
except:
    print("invalid input")
    
def Main():    
    global modFolder
    if ans == 1:
        name = input("Name the mod version:\n> ")
        
        newDirectory = f"{versionFolder}/Versions/{name}"
        
        try:
            os.makedirs(newDirectory)
        except FileExistsError:
            print(f"The version \"{name}\" already exists. Try again with a new name.")
            return
        
        print("Moving files...")
        
        for file in os.listdir(modFolder):
            filename = os.fsdecode(file)
            fullFileName = f"{modFolder}/{filename}"
            try:
                if not os.path.isdir(fullFileName):
                    shutil.copyfile(fullFileName, f"{newDirectory}/{filename}")
                    print(f"Copying {filename}")
                else:
                    print(f"{filename} is a folder. Will not copy")
            except OSError:
                print(f"Issue with {fullFileName}")
    elif ans == 2:
        askStr = ""
        index = 1
        lookUpTable:list[str] = []
        for file in os.listdir(f"{versionFolder}/Versions/"):
            filename = os.fsdecode(file)
            fullFileName = f"{versionFolder}/Versions/{filename}"
            try:
                if os.path.isdir(fullFileName):
                    askStr = f"{askStr}{index}: {filename}\n"
                    index += 1
                    lookUpTable.append(fullFileName)
            except OSError:
                print(f"Issue with {fullFileName}")
        askStr = f"{askStr}> "
        
        try:
            folderIndex = int(input(askStr))
        except:
            print("Invalid Input")
            return
        
        if folderIndex <= 0 or folderIndex > index:
            print("Invalid Input")
            return
        
        selectedVersion = lookUpTable[folderIndex-1]
        
        try:
            confirm = input("ARE YOU SURE YOU WANT TO DO THIS. THIS WILL WIPE THE MODS FOLDER CLEAR!!!!\n(y/n)\n> ")
        except:
            return
        
        if confirm != "y":
            return
        
        shutil.rmtree(modFolder)
        os.makedirs(modFolder)
        
        for file in os.listdir(selectedVersion):
            filename = os.fsdecode(file)
            fullFileName = f"{selectedVersion}/{filename}"
            try:
                if not os.path.isdir(fullFileName):
                    shutil.copyfile(fullFileName, f"{modFolder}/{filename}")
                    print(f"Copying {filename}")
                else:
                    print(f"{filename} is a folder. Will not copy")
            except OSError:
                print(f"Issue with {fullFileName}")
    elif ans == 3:
        askStr = ""
        index = 1
        lookUpTable:list[str] = []
        for file in os.listdir(f"{versionFolder}/Versions/"):
            filename = os.fsdecode(file)
            fullFileName = f"{versionFolder}/Versions/{filename}"
            try:
                if os.path.isdir(fullFileName):
                    askStr = f"{askStr}{index}: {filename}\n"
                    index += 1
                    lookUpTable.append(fullFileName)
            except OSError:
                print(f"Issue with {fullFileName}")
        askStr = f"{askStr}> "
        
        try:
            folderIndex = int(input(askStr))
        except:
            print("Invalid Input")
            return
        
        if folderIndex <= 0 or folderIndex > index:
            print("Invalid Input")
            return
        
        selectedVersion = lookUpTable[folderIndex-1]
        
        try:
            confirm = input("ARE YOU SURE YOU WANT TO DO THIS? THIS WILL REPLACE THE MOD FOLDER\n(y/n)\n> ")
        except:
            return
        
        if confirm != "y":
            return
        
        #swaps the file paths cuz I am lazy
        temp = modFolder
        modFolder = selectedVersion
        selectedVersion = temp
        
        shutil.rmtree(modFolder)
        os.makedirs(modFolder)
        
        for file in os.listdir(selectedVersion):
            filename = os.fsdecode(file)
            fullFileName = f"{selectedVersion}/{filename}"
            try:
                if not os.path.isdir(fullFileName):
                    shutil.copyfile(fullFileName, f"{modFolder}/{filename}")
                    print(f"Copying {filename}")
                else:
                    print(f"{filename} is a folder. Will not copy")
            except OSError:
                print(f"Issue with {fullFileName}")
                
Main()