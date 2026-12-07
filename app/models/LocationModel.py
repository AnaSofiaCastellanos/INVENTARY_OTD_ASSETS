from app.db.db import connect
class LocationModel:
    def __init__(self,name:str):
        self.name:str=name