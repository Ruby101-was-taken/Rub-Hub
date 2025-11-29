import os, subprocess
from typing import Dict


def AddComponentToList(cls):
    allComponentTypes[cls.__name__] = cls
    return cls

class Component:
    def __init__(self) -> None:
        pass
    def Chosen(self):
        pass
    
allComponentTypes:Dict[str, type] = {}
    
@AddComponentToList
class LoadMenu(Component):
    def __init__(self, menu:str) -> None:
        super().__init__()
        self.menu = menu
    def Chosen(self):
        from RubHub.Core.menuManager import MenuManager
        from RubHub.Core.menu import Menu
        try:
            MenuManager.SetMenu(Menu(self.menu))
        except FileNotFoundError:
            from RubHub.Core.menuManager import MenuManager
            MenuManager.SetError(f"{self.menu} does not exist")
        return super().Chosen()
    
@AddComponentToList
class OpenFile(Component):
    def __init__(self, filePath:str) -> None:
        super().__init__()
        self.filePath = filePath
    def Chosen(self):
        try:
            os.startfile(self.filePath)
        except FileNotFoundError:
            from RubHub.Core.menuManager import MenuManager
            MenuManager.SetError(f"File, {self.filePath}, not found")
        return super().Chosen()
    
@AddComponentToList
class OpenFolder(Component):
    def __init__(self, filePath:str) -> None:
        super().__init__()
        self.filePath = filePath
    def Chosen(self):
        try:
            os.startfile(self.filePath)
        except FileNotFoundError:
            from RubHub.Core.menuManager import MenuManager
            MenuManager.SetError(f"Folder, {self.filePath}, not found")
        return super().Chosen()
    
@AddComponentToList
class RunPython(Component):
    def __init__(self, filePath:str) -> None:
        super().__init__()
        self.filePath = filePath
    def Chosen(self):
        subprocess.run(["python", self.filePath])
        return super().Chosen()