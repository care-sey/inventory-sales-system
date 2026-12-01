""" Sales inventory system for a small store """
import sqlite3

def create_tables():
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS products 
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0 )
    """)
    conn.commit()
    conn.close()

create_tables()