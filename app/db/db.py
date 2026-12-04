import sqlite3

RUTA = "database/inventario.db"

def conectar():
    con = sqlite3.connect(RUTA)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con