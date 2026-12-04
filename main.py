""" Sales inventory system for a small store """
import sqlite3
from datetime import date
  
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
        print("=== MENU ===")
        print("1. Add product")
        print("2. List product")
        print("3. Restock product")
        print("4. Record sale")
        print("5. Exit")

        user_choice = input("Enter your choice: ")

        if user_choice == "1":
            name = input("Product name: ")
            price = float(input("Price: "))
            stock = int(input("Stock: "))
            add_product(name, price, stock)
            print("Product was added")
            print("=====================")
        elif user_choice == "2":
            list_product()
        elif user_choice == "3":
            list_product()
            stock_id = int(input("Product id: "))
            product = get_product(stock_id)
            if product is None:
                print("Product not found")
                continue
            quantity = int(input("Quantity: "))
            restock_product(stock_id, quantity)
            list_product()
            print("=====================")
        elif user_choice == "4":
            list_product()
            stock_id = int(input("Product id: "))
            product = get_product(stock_id)
            if product is None:
                print("Product not found")
                continue
            product_id, name, price, stock = product
            quantity = int(input("Sold quantity: "))
            if quantity < 1 or quantity> stock:
                print("Not enough stock")
                continue
            record_sale(product_id, quantity, price)
            print(F"===Sold {quantity} x {name}. Total: {quantity * price}===")
            list_product()
            print("=====================")
        elif user_choice == "5":
            print("Exit")
            break
        else:
            print("The choice is invalid")

def restock_product(product_id, quantity):
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute("UPDATE products SET stock = stock + ? WHERE id = ?", (quantity, product_id))
    print("Restocked successfully")
    conn.commit()
    conn.close()
    
def get_product(product_id):
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute(" SELECT id, name, price, stock FROM products WHERE id = ?", (product_id,))
    row = cur.fetchone()
    conn.close()
    return row

def record_sale(product_id,  quantity, price_sale):
    sale_date = date.today().isoformat()
    conn = sqlite3.connect("shop_inventory.db")
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")
    cur.execute("INSERT INTO sales (product_id, quantity, price_sale, sale_date) VALUES (?, ?, ?, ?)",
    (product_id, quantity, price_sale, sale_date ))
    cur.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (quantity, product_id))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()
    record_sale(2, 18, 50)
