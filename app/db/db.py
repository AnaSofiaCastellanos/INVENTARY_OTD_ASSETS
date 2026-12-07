import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ROUTE = os.path.join(BASE_DIR, "inventary.db")

def connect():
    con = sqlite3.connect(ROUTE)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con