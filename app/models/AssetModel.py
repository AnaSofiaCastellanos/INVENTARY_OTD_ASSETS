import datetime

from app.db.db import connect

class AssetModel:
    def __init__(self, idCategoria:int, idVariante:int, nombre:str, serial:str, marca:str, modelo:str, estado:str, unidad:int, stockActual:int, 
                 stockMinimo:int, idUbicacion:int, observacion:str, activo:bool, creadoEn:datetime):
        self.idCategoria:int =idCategoria
        self.idVariante:int=idVariante
        self.nombre:str=nombre
        self.serial:str=serial
        self.marca:str=marca
        self.modelo:str=modelo
        self.estado:str=estado
        self.unidad:int=unidad
        self.stockActual:int=stockActual
        self.stockMinimo:int=stockMinimo
        self.idUbicacion:int=idUbicacion
        self.observacion:str=observacion
        self.activo:bool=activo
        self.creadoEn:datetime=creadoEn

