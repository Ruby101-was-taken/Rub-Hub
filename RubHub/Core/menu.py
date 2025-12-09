from RubHub.Core.menuOption import MenuOption
from typing import List
from Util.jsonParse import parseJsonFile
from RubHub.Core.loadMenuOption import LoadMenuOption
import os

class Menu:
    def __init__(self, path:str):
        self.path = path
        self.ReloadMenu()
    def ReloadMenu(self):
        self.info = {}
        self.menuName:str = self.path.split("/")[-1] if len(self.path) > 0 else "Main Menu"
        fullPath = f"Menus/{self.path}"
        self.menuString:str = ""
        self.options:List[MenuOption] = []
        self.topMenu:Menu
    
        options:list[MenuOption] = []
        for file in os.listdir(fullPath):
            filename = os.fsdecode(file)
            if filename.endswith(".json"):
                option = parseJsonFile(f"{fullPath}/{filename}")
                if "format" in option:
                    options.append(LoadMenuOption(option))
                    
        options.sort(key=lambda x: x.index)
        for opt in options:
            self.AddMenuOption(opt)
        
    def AddMenuOption(self, option:MenuOption):
        self.options.append(option)
        name = option.name
        if len(option.desc) > 0:
            name = f"{name} - {option.desc}"
        self.menuString = f"{self.menuString}{len(self.options)}: {name}\n"
        
    def SetAttribute(self, dictionary, key, defaultValue):
        if key in dictionary:
            return dictionary[key]
        else: 
            return defaultValue
        
        
    def ChoseOption(self, option:int):
        if -1 < option-1 < len(self.options):
            self.options[option-1].Chosen()
        else:
            from RubHub.Core.menuManager import MenuManager
            MenuManager.SetError(f"{option} is not a valid choice.\nTry again")