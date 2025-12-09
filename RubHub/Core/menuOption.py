from RubHub.Core.actionTypes import ActionTypes
from RubHub.Core.menuOptionComponents import allComponentTypes, Component
from typing import List

class MenuOption:
    def __init__(self):
        self.name:str
        self.action:list
        self.desc:str
        self.index:int
        
    def LoadActions(self):
        self.actionType:ActionTypes
        self.components:List[Component] = []
        for action in self.action:
            actionName = list(action.keys())[0]
            if actionName in allComponentTypes:
                self.components.append(allComponentTypes[actionName](action[actionName]))
        
        
    def Chosen(self):
        print("=====")
        for component in self.components:
            component.Chosen()
        
        