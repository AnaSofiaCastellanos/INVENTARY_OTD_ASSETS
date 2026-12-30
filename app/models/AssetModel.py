import datetime
import sqlite3
from app.db.db import connect

SELECT_ASSETS = (
    "SELECT a.id, a.name, a.serial, a.brand, a.model, a.status, a.condition, a.current_stock, a.created_at,"
    " a.category_id, a.variant_id, a.location_id, a.unit, a.min_stock, a.notes, a.active, a.station, a.site_id, "
    " c.name AS category, v.name AS variant, l.name AS location, s.name AS site, c.control AS control "
    " FROM assets a"
    " INNER JOIN categories c ON c.id = a.category_id"
    " LEFT JOIN variants v ON v.id = a.variant_id"
    " INNER JOIN locations l ON l.id = a.location_id"
    " LEFT JOIN sites s ON s.id = a.site_id")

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
    def createAsset(name:str, category_id:int, variant_id:int, serial:str, status:str, condition:str,  brand:str, model:str,unit:str, current_stock:int, min_stock:int, location_id:int, site_id:int, station:str, notes:str):
        conn=connect()
        try: 
            cursor=conn.execute("INSERT INTO assets (category_id, variant_id, name, serial,"
            " brand, model, status, unit, current_stock,"
            " min_stock, location_id, notes, condition, station, site_id) "
            "   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (category_id, variant_id, name, serial, brand, model, status, unit,
            current_stock, min_stock, location_id, notes, condition, station,site_id))
            conn.commit()

            return cursor.lastrowid
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateAsset(id, category_id:int, variant_id:int, name:str, serial:str, brand:str, model:str, status:str, unit:str, current_stock:int, min_stock:int, location_id:int, notes:str, condition:str,station:str, site_id:int):
        conn=connect()
        try:
            cursor=conn.execute("UPDATE assets SET category_id = ?, variant_id = ?, name = ?, serial = ?,"
            " brand = ?, model = ?, status = ?, unit = ?, current_stock = ?,"
            " min_stock = ?, location_id = ?, notes = ?, condition = ?, station=?, site_id=?"
            " WHERE id = ?",
            (category_id, variant_id, name, serial, brand, model, status, unit,
             current_stock, min_stock, location_id, notes, condition, station,site_id, id))
            conn.commit()

            return cursor.rowcount == 1
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateAssetTransaction(id:int, current_stock:int, location_id:int, station:str=None):
        conn=connect()
        try:
            cursor=conn.execute("UPDATE assets SET current_stock = ?, location_id = ?, station=? "
            " WHERE id = ?",
            (current_stock, location_id, station, id))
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
    def getAll(site_id=None, date_from=None, date_to=None):
        conn = connect()
        try:
            assets = conn.execute(
                SELECT_ASSETS + " WHERE (? IS NULL OR a.site_id = ?)"
                " AND (? IS NULL OR date(a.created_at, 'localtime') >= ?)"
                " AND (? IS NULL OR date(a.created_at, 'localtime') <= ?)"
                " ORDER BY a.id ASC",
            (site_id, site_id, date_from, date_from, date_to, date_to))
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
    def getRecent(site_id:int=None, limit: int = 5):
        conn = connect()
        try:
            if site_id:
                assets = conn.execute(
                    SELECT_ASSETS + " WHERE a.active = 1 AND a.site_id=?"
                    " ORDER BY a.created_at DESC, a.id DESC LIMIT ?", (site_id, limit))
            else: 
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
                " FROM locations l"
                " LEFT JOIN assets a ON a.location_id = l.id"
                " GROUP BY l.id"
                " ORDER BY l.name ASC")
            conn.commit()
            query.fetchone()

            return query["total_assets"] 
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getBelowMinStock(site_id=None):
        conn = connect()
        try:
            if site_id:
                assets = conn.execute(
                    "SELECT id, name, current_stock, min_stock FROM assets"
                    " WHERE current_stock < min_stock AND active = 1 AND site_id=? "
                    " ORDER BY name ASC",(site_id, ))
            else: 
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
                "WHERE t.asset_id = ? "
                " ORDER BY t.created_at DESC, t.id DESC;", (id,))
            return transactions.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()
    @staticmethod
    def getSummary(site_id=None):
        conn = connect()
        try:
            row = conn.execute(
                "SELECT COUNT(a.id) AS total_assets,"
                " COALESCE(SUM(a.status = 'operativo'), 0) AS functional,"
                " COALESCE(SUM(a.status = 'dañado'), 0) AS damaged,"
                " COALESCE(SUM(a.status = 'en reparación'), 0) AS repair,"
                " COALESCE(SUM(a.status = 'de baja'), 0) AS on_leave,"
                " COALESCE(SUM(a.current_stock), 0) AS current_stock,"
                " COALESCE(SUM(a.current_stock <= 0), 0) AS out_stock,"
                " COALESCE(SUM(a.current_stock < a.min_stock), 0) AS min_stock,"
                " COALESCE(SUM(a.condition = 'nuevo'), 0) AS news,"
                " COALESCE(SUM(a.condition = 'usado'), 0) AS used"
                " FROM assets a"
                " INNER JOIN locations l ON l.id = a.location_id"
                " WHERE a.active = 1 AND (? IS NULL OR a.site_id = ?)",
                (site_id, site_id))
            return row.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()



    
        

        













