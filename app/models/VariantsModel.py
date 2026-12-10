import sqlite3
from app.db.db import connect

class VariantsModel:
    def __init__(self, category_id: int, name: str):
        self.category_id: int = category_id
        self.name: str = name

    @staticmethod
    def getAllVariants():
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, category_id, name FROM variants")
            variants = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return []
        finally:
            conn.close()
        return variants

    @staticmethod
    def getVariantById(variant_id: int):
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, category_id, name FROM variants WHERE id = ?", (variant_id,))
            variant = cursor.fetchone()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return None
        finally:
            conn.close()
        return variant

    @staticmethod
    def getVariantsByName(name: str):
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, category_id, name FROM variants WHERE name = ?", (name,))
            variants = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return []
        finally:
            conn.close()
        return variants