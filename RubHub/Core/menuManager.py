from RubHub.Core.menu import Menu
import os, sys, time
from typing import List

class MenuManager:
    currentMenu:Menu
    path:List[str] = []
    errorMessage:str = ""
    
    titleStr:str = """\r\n\r\n ________  ___  ___  ________          ___  ___  ___  ___  ________     \r\n|\\   __  \\|\\  \\|\\  \\|\\   __  \\        |\\  \\|\\  \\|\\  \\|\\  \\|\\   __  \\    \r\n\\ \\  \\|\\  \\ \\  \\\\\\  \\ \\  \\|\\ /_       \\ \\  \\\\\\  \\ \\  \\\\\\  \\ \\  \\|\\ /_   \r\n \\ \\   _  _\\ \\  \\\\\\  \\ \\   __  \\       \\ \\   __  \\ \\  \\\\\\  \\ \\   __  \\  \r\n  \\ \\  \\\\  \\\\ \\  \\\\\\  \\ \\  \\|\\  \\       \\ \\  \\ \\  \\ \\  \\\\\\  \\ \\  \\|\\  \\ \r\n   \\ \\__\\\\ _\\\\ \\_______\\ \\_______\\       \\ \\__\\ \\__\\ \\_______\\ \\_______\\\r\n    \\|__|\\|__|\\|_______|\\|_______|        \\|__|\\|__|\\|_______|\\|_______|"""
    
    @staticmethod
    def SetMenu(menu:Menu, addToPath:bool=True):
        setOldMenu = True
        try:
            oldMenu:Menu = MenuManager.currentMenu
        except:
            setOldMenu = False
        MenuManager.currentMenu = menu
        if addToPath:
            MenuManager.path.append(menu.menuName)
            if setOldMenu:
                menu.topMenu = oldMenu
        else:
            MenuManager.path.pop(-1)
            
    @staticmethod
    def SetError(message:str):
        MenuManager.errorMessage = message
    
    @staticmethod
    def DisplayMenu():
        # os.system("cls")
        print(MenuManager.titleStr)
        if len(MenuManager.errorMessage) > 0:
            print(f"\n{MenuManager.CreateErrorMessage(MenuManager.errorMessage)}")
            MenuManager.errorMessage = ""
        print(f"\nPath:\n{MenuManager.CreatePathString()}")
        if len(MenuManager.path) > 1:
            print(f"{MenuManager.currentMenu.menuString}0: Back")
        else:
            print(f"{MenuManager.currentMenu.menuString}0: Quit")
    @staticmethod
    def PickOption():
        inpt = input("> ")
        try:
            ans:int = int(inpt)
        except ValueError:
            if inpt.lower() == "q":
                MenuManager.Exit()
            elif inpt.lower() == "n":
                MenuManager.SetError("Will be add menu option.")
                return
            elif inpt == ":3":
                MenuManager.SetError("haiiii :3")
                return
            else:
                MenuManager.SetError("Invalid input.")
                return
        if ans == 0:
            try:
                if not MenuManager.currentMenu.topMenu is None:
                    MenuManager.SetMenu(MenuManager.currentMenu.topMenu, False)
                else:
                    MenuManager.Exit()
            except AttributeError:
                MenuManager.Exit()
        else:
            MenuManager.currentMenu.ChoseOption(ans)
                
    @staticmethod
    def CreatePathString() -> str:
        returnString = ""
        first:bool = True
        for name in MenuManager.path:
            if not first:
                returnString = f"{returnString} > {name}"
            else:
                returnString = f"{name}"
                first = False
        return returnString
    
    @staticmethod
    def CreateErrorMessage(message:str) -> str:
        returnString = ""
        lines = message.split("\n")
        longestLine = 0
        for line in lines:
            if len(line) > longestLine:
                longestLine = len(line)
            
        equalsLine = ""
        for _ in range(longestLine+2):
            equalsLine = f"{equalsLine}="
        
        equalsLine = f"|{equalsLine}|"
        
        newMessage = ""
        
        for line in lines:
            gap = ""
            for _ in range(longestLine-len(line)+1):
                gap = f"{gap} "
            newMessage = f"{newMessage}| {line}{gap}|\n"
        
        returnString = f"{equalsLine}\n{newMessage}{equalsLine}"
            
        return returnString
           
    @staticmethod     
    def Exit():
        print("Goodbye")
        sys.exit()
        
