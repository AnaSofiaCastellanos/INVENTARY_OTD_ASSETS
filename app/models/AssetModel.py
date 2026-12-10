import datetime
import sqlite3
from app.db.db import connect

SELECT_ASSETS = (
    "SELECT a.id, a.name, a.serial, a.brand, a.model, a.status, a.current_stock,"
    " c.name AS category, v.name AS variant, l.name AS location"
    " FROM assets a"
    " INNER JOIN categories c ON c.id = a.category_id"
    " LEFT JOIN variants v ON v.id = a.variant_id"
    " INNER JOIN locations l ON l.id = a.location_id")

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

    @staticmethod
    def getAll():
        conn = connect()
        try:
            assets = conn.execute(SELECT_ASSETS + " ORDER BY a.id ASC")
            return assets.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getActive():
        conn = connect()
        try:
            assets = conn.execute(SELECT_ASSETS + " WHERE a.active = 1 ORDER BY a.id ASC")
            return assets.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getById(id: int):
        conn = connect()
        try:
            asset = conn.execute(SELECT_ASSETS + " WHERE a.id = ? AND a.active = 1", (id,))
            return asset.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getByName(name: str):
        conn = connect()
        try:
            asset = conn.execute(
                SELECT_ASSETS + " WHERE a.name = ? AND a.active = 1 ORDER BY a.id ASC LIMIT 1", (name,))
            return asset.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def countLocationAssets(id:int):
        conn=connect()
        try:
            query=conn.execute("SELECT l.id, l.name, COUNT(a.id) AS total_assets"
                "FROM locations l"
                "LEFT JOIN assets a ON a.location_id = l.id"
                "GROUP BY l.id"
                "ORDER BY l.name ASC")
            conn.commit()
            query.fetchone()

            return query["total_assets"] 
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

        

        













