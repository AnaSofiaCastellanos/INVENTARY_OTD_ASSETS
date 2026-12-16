import sqlite3
from app.db.db import connect

# Cada variante con el nombre de su categoría y las unidades en stock que la usan
SELECT_VARIANT = (
    "SELECT v.id, v.category_id, v.name, c.name AS category, v.active, "
    " COALESCE(SUM(a.current_stock), 0) AS total_stock"
    " FROM variants v"
    " INNER JOIN categories c ON c.id = v.category_id"
    " LEFT JOIN assets a ON a.variant_id = v.id")

SELECT_VARIANT_SITE = (
    "SELECT v.id, v.category_id, v.name, c.name AS category, v.active,"
    " COALESCE(SUM(a.current_stock), 0) AS total_stock"
    " FROM variants v"
    " INNER JOIN categories c ON c.id = v.category_id"
    " LEFT JOIN assets a ON a.variant_id = v.id"
    " AND (? IS NULL OR a.site_id IN (SELECT id FROM locations WHERE site_id = ?))")

class VariantsModel:
    def __init__(self, category_id: int, name: str):
        self.category_id: int = category_id
        self.name: str = name

    @staticmethod
    def createVariant(category_id: int, name: str) -> int:
        conn = connect()
        try:
            row = conn.execute(
                "INSERT INTO variants (category_id, name) VALUES(?, ?)",
                (category_id, name))
            conn.commit()

            return row.lastrowid
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    @staticmethod   
    def updateStatus(variant_id: int, status: int) -> bool:
        conn = connect()
        try:
            conn.execute(
                "UPDATE variants SET active = ? WHERE id = ?",
                (status, variant_id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def getAllVariants(site_id=None):
        conn = connect()
        try:
            variants = conn.execute(SELECT_VARIANT_SITE + " GROUP BY v.id ORDER BY v.id ASC",  (site_id, site_id))
            return variants.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getVariantById(variant_id: int):
        conn = connect()
        try:
            variant = conn.execute(SELECT_VARIANT + " WHERE v.id = ? GROUP BY v.id", (variant_id,))
            return variant.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getVariantsByName(name: str):
        conn = connect()
        try:
            variants = conn.execute(
                SELECT_VARIANT + " WHERE v.name = ? GROUP BY v.id ORDER BY c.name ASC", (name,))
            return variants.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def updateVariant(variant_id: int, category_id: int, name: str) -> bool:
        conn = connect()
        try:
            conn.execute(
                "UPDATE variants SET category_id = ?, name = ? WHERE id = ?",
                (category_id, name, variant_id))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()