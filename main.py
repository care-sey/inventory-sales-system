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
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sales
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    price_sale REAL NOT NULL,
    sale_date TEXT NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id))
    """)
    conn.commit()
    conn.close()

def add_product(name, price, stock):
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute(
    "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
    (name, price, stock)
    )
    conn.commit()
    conn.close()

def list_product():
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute(" SELECT id, name, price, stock FROM products ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("No products yet")
    for product_id, name, price, stock in rows:
        print(f"Product name: {name} ID: {product_id} Product price {price} Number of Stocks {stock}")

def main():

    create_tables()

    while True:
        print("1. Add product")
        print("2. List product")
        print("3. Exit")

        user_choice = input("Enter your choice: ")

        if user_choice == "1":
            name = input("Product name: ")
            price = float(input("Price: "))
            stock = int(input("Stock: "))
            add_product(name, price, stock)
            print("Product was added")
        elif user_choice == "2":
            list_product()
        elif user_choice == "3":
            print("Exit")
            break
        else:
            print("The choice is invalid")
if __name__ == "__main__":
    main()