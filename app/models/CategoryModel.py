from app.db.db import connect

class CategoryModel:
    def __init__(self, name:str, control:str, active:bool):
        self.name:str=name
        self.control:str=control
        self.active:bool=active
    

        
