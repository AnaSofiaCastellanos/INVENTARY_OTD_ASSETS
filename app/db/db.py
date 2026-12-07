import sqlite3

ROUTE = "database/inventary.db"

def connect():
    con = sqlite3.connect(ROUTE)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con