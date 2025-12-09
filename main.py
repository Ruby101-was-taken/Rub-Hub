import os
from RubHub.Core.menuManager import MenuManager
from RubHub.Core.menu import Menu
os.system("cls")

print("Welcome to RubHub")



run:bool = True
MenuManager.SetMenu(Menu(""))

while run:
    try:
        MenuManager.DisplayMenu()
        MenuManager.PickOption()
    except KeyboardInterrupt:
        print()
        MenuManager.Exit()
    