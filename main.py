import os
from RubHub.Core.menuManager import MenuManager
from RubHub.Core.menu import Menu
os.system("cls")

print("Welcome to RubHub")



run:bool = True
MenuManager.SetMenu(Menu("MainMenu.json"))

while run:
    try:
        MenuManager.DisplayMenu()
        MenuManager.PickOption()
    except KeyboardInterrupt:
        print()
        MenuManager.Exit()
    