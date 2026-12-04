from app.db import conectar

class CategoriesModel:
    def __init__(self, name:str, control:str, active:bool):
        self.name:str=name
        self.control:str=control
        self.active:bool=active
    

        
