import datetime
import sqlite3
from app.db.db import connect

SELECT_ASSETS = (
    "SELECT a.id, a.name, a.serial, a.brand, a.model, a.status, a.condition, a.current_stock, a.created_at,"
    " a.category_id, a.variant_id, a.location_id, a.unit, a.min_stock, a.notes, a.active, a.station, "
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
    def createAsset(name:str, category_id:int, variant_id:int, serial:str, status:str, condition:str,  brand:str, model:str,unit:str, current_stock:int, min_stock:int, location_id:int, station:str, notes:str):
        conn=connect()
        try: 
            cursor=conn.execute("INSERT INTO assets (category_id, variant_id, name, seriaL,"
            " brand, model, status, unit, current_stock,"
            " min_stock, location_id, notes, condition, station",
            (category_id, variant_id, name, serial, brand, model, status, unit,
            current_stock, min_stock, location_id, notes, condition, station))
            conn.commit()

            return cursor.lastrowid
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateAsset(id, category_id:int, variant_id:int, name:str, serial:str, brand:str, model:str, status:str, unit:str, current_stock:int, min_stock:int, location_id:int, notes:str, condition:str,station:str):
        conn=connect()
        try:
            cursor=conn.execute("UPDATE assets SET category_id = ?, variant_id = ?, name = ?, serial = ?,"
            " brand = ?, model = ?, status = ?, unit = ?, current_stock = ?,"
            " min_stock = ?, location_id = ?, notes = ?, condition = ?, station=?"
            " WHERE id = ?",
            (category_id, variant_id, name, serial, brand, model, status, unit,
             current_stock, min_stock, location_id, notes, condition, station, id))
            conn.commit()

            return cursor.rowcount == 1
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def saveComputerDetails(asset_id:int, processor:str, ram_gb:int, disk_type:str, storage_gb:int, disk_serial:str) -> bool:
        conn=connect()
        try:
            conn.execute(
                "INSERT OR REPLACE INTO computer_details"
                " (asset_id, processor, ram_gb, disk_type, storage_gb, disk_serial)"
                " VALUES (?,?,?,?,?,?)",
                (asset_id, processor, ram_gb, disk_type, storage_gb, disk_serial))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateStatus(id:int, active:int)->bool:
        conn=connect()
        try:
            conn.execute(
                "UPDATE assets SET active=? WHERE id=?", (active, id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()
            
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
            asset = conn.execute(SELECT_ASSETS + " WHERE a.id = ?", (id,))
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
    def getRecent(limit: int = 5):
        conn = connect()
        try:
            assets = conn.execute(
                SELECT_ASSETS + " WHERE a.active = 1"
                " ORDER BY a.created_at DESC, a.id DESC LIMIT ?", (limit,))
            return assets.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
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

    @staticmethod
    def countAssets(total_assets:bool=None, functional_status:bool=None, damaged_status:bool=None, repair_status:bool=None,on_leave_status:bool=None, current_stock:bool=None, out_stock:bool=None, min_stock:bool=None, id: int = None, news:bool=None, used:bool=None):
        conn = connect()
        try:
            if id is not None: 
                params=(id,)
                if(total_assets):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND active=1"

                if(functional_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND status='operativo' AND active=1"

                if(damaged_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND  status='dañado' AND active=1"

                if(repair_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND status='en reparación' AND active=1"

                if(on_leave_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND status='de baja' AND active=1"

                if(current_stock):
                    query = "SELECT COALESCE(SUM(current_stock), 0) AS total_assets FROM assets WHERE location_id = ? AND active=1"

                if(out_stock):
                    query = "SELECT COUNT(id) AS total_assetsFROM assets WHERE location_id = ? AND current_stock<=0 AND active=1"

                if(min_stock):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND current_stock<min_stock AND active=1"

                if(news):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND condition='nuevo' AND active=1"

                if(used):
                   query = "SELECT COUNT(id) AS total_assets FROM assets WHERE location_id = ? AND condition='usado' AND active=1"

            else:
                params=()
                if(total_assets):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE active=1"
                
                if(functional_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE status='operativo' AND active=1"
                
                if(damaged_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE status='dañado' AND active=1"
                
                if(repair_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE status='en reparación' AND active=1"

                if(on_leave_status):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE status='de baja' AND active=1"
                
                if(current_stock):
                    query = "SELECT COALESCE(SUM(current_stock), 0) AS total_assets FROM assets WHERE active=1"
                
                if(out_stock):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE current_stock<=0 AND active=1"
                
                if(min_stock):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE current_stock<min_stock AND active=1"

                if(news):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE condition='nuevo' AND active=1"
                
                if(used):
                    query = "SELECT COUNT(id) AS total_assets FROM assets WHERE condition='usado' AND active=1"

            row = conn.execute(query, params).fetchone()
            return row["total_assets"]
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getBelowMinStock():
        conn = connect()
        try:
            assets = conn.execute(
                "SELECT id, name, current_stock, min_stock FROM assets"
                " WHERE current_stock < min_stock AND active = 1"
                " ORDER BY name ASC")
            return assets.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getComputerDetails(id: int):
        conn = connect()
        try:
            details = conn.execute(
                "SELECT processor, ram_gb, disk_type, storage_gb, disk_serial"
                " FROM computer_details WHERE asset_id = ?", (id,))
            return details.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getAssetHistorial(id:int):
        conn=connect()
        try:
            historial=conn.execute(
                "SELECT datetime(h.created_at, 'localtime') AS created_at, h.status,  "
                "l.name AS location, u.name AS user, h.notes "
                "FROM asset_history h "
                "INNER JOIN locations l ON l.id = h.location_id "
                "INNER JOIN users u ON u.id = h.user_id "
                "WHERE h.asset_id = ? "
                "ORDER BY h.created_at DESC, h.id DESC;",(id,))
            return historial.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getTransactions(id:int):
        conn=connect()
        try:
            transactions=conn.execute(
                "SELECT datetime(t.created_at, 'localtime') AS created_at, t.type, t.quantity, "
                "u.name AS user, s.name AS supplier, t.notes "
                "FROM transactions t "
                "INNER JOIN users u ON u.id = t.user_id "
                "LEFT JOIN suppliers s ON s.id = t.supplier_id "
                "WHERE t.asset_id = ?"
                "ORDER BY t.created_at DESC, t.id DESC;", (id,))
            return transactions.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()



    
        

        













