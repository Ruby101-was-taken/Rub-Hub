
from RubHub.Core.menuOption import MenuOption

def LoadMenuOption(json) -> MenuOption:
    formatVersion:int = json["format"]
    
    match formatVersion:
        case 1:
            return LoadFormat1(json)
        
        case _:
            return LoadFormat1(json)
        
def GetAttribute(dictionary, key, defaultValue):
        if key in dictionary:
            return dictionary[key]
        else: 
            return defaultValue

def LoadFormat1(json) -> MenuOption:
    opt = MenuOption()
    
    opt.name = GetAttribute(json, "name", "un-named option")
    opt.desc = GetAttribute(json, "dec", "")
    opt.action = GetAttribute(json, "action", [])
    
    opt.index = GetAttribute(json, "index", 1)
    opt.LoadActions()
    
    return opt