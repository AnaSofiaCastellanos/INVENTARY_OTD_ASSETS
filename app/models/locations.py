from app.db import connect
class LocationsModel:
    def __init__(self,name:str):
        self.name:str=name