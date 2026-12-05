"""Sales inventory system for a small store."""
import sqlite3
from datetime import date

DB_NAME = "shop_inventory.db"


# ---------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------
def get_connection():
    """Open the database with foreign keys switched on."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    """Create the products and sales tables if they don't exist yet."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS products
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0)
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


# ---------------------------------------------------------------
# Product functions
# ---------------------------------------------------------------
def add_product(name, price, stock):
    """Add a product. Returns False if a product with that name exists."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM products WHERE LOWER(name) = LOWER(?)", (name,))
    if cur.fetchone():
        conn.close()
        return False
    cur.execute(
        "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
        (name, price, stock),
    )
    conn.commit()
    conn.close()
    return True


def list_product():
    """Print every product."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, price, stock FROM products ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("No products yet")
        return
    for product_id, name, price, stock in rows:
        print(f"ID: {product_id} | {name} | Price: {price:,.2f} | Stock: {stock}")


def get_product(product_id):
    """Return (id, name, price, stock) for one product, or None."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, price, stock FROM products WHERE id = ?",
        (product_id,),
    )
    row = cur.fetchone()
    conn.close()
    return row


def restock_product(product_id, quantity):
    """Add stock to a product. Returns True if the product was found."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE products SET stock = stock + ? WHERE id = ?",
        (quantity, product_id),
    )
    updated = cur.rowcount > 0
    conn.commit()
    conn.close()
    return updated


# ---------------------------------------------------------------
# Sales functions
# ---------------------------------------------------------------
def record_sale(product_id, quantity, price_sale):
    """Record a sale and lower the stock. Returns False if stock is too low."""
    sale_date = date.today().isoformat()
    conn = get_connection()
    cur = conn.cursor()
    # The stock check lives in the UPDATE itself, so stock can never go negative
    cur.execute(
        "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
        (quantity, product_id, quantity),
    )
    if cur.rowcount == 0:
        conn.close()
        return False
    cur.execute(
        "INSERT INTO sales (product_id, quantity, price_sale, sale_date) "
        "VALUES (?, ?, ?, ?)",
        (product_id, quantity, price_sale, sale_date),
    )
    conn.commit()  # one commit: the stock change and the sale save together
    conn.close()
    return True


def list_sales():
    """Print every sale with its product name."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT sales.sale_date, products.name, sales.quantity, sales.price_sale
    FROM sales
    JOIN products ON sales.product_id = products.id
    ORDER BY sales.sale_date, sales.id
    """)
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("No sales yet")
        return
    for sale_date, name, quantity, price_sale in rows:
        total = quantity * price_sale
        print(
            f"{sale_date} | {name} | Qty: {quantity} | "
            f"Price: {price_sale:,.2f} | Total: {total:,.2f}"
        )


# ---------------------------------------------------------------
# Input helpers (they repeat the question until the answer is valid)
# ---------------------------------------------------------------
def ask_text(prompt):
    """Ask for text that is not empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This cannot be empty.")


def ask_int(prompt, minimum=None):
    """Ask for a whole number, optionally with a minimum value."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"The number must be at least {minimum}.")
            continue
        return value


def ask_float(prompt, minimum=None):
    """Ask for a number (decimals allowed), optionally with a minimum value."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if minimum is not None and value < minimum:
            print(f"The number must be at least {minimum}.")
            continue
        return value


def choose_product():
    """Show the products, ask for an id, and return that product (or None)."""
    list_product()
    product_id = ask_int("Product id: ")
    product = get_product(product_id)
    if product is None:
        print("Product not found")
    return product


# ---------------------------------------------------------------
# Menu
# ---------------------------------------------------------------
def main():
    """Run the menu."""
    create_tables()

    while True:
        print("=== MENU ===")
        print("1. Add product")
        print("2. List product")
        print("3. Restock product")
        print("4. Record sale")
        print("5. List sales")
        print("6. Exit")

        user_choice = input("Enter your choice: ").strip()

        if user_choice == "1":
            name = ask_text("Product name: ")
            price = ask_float("Price: ", minimum=0)
            stock = ask_int("Stock: ", minimum=0)
            if add_product(name, price, stock):
                print("Product was added")
            else:
                print("A product with that name already exists")
            print("=====================")

        elif user_choice == "2":
            list_product()

        elif user_choice == "3":
            product = choose_product()
            if product is None:
                continue
            product_id, name, _, _ = product
            quantity = ask_int("Quantity to add: ", minimum=1)
            restock_product(product_id, quantity)
            print(f"Restocked {quantity} x {name}")
            list_product()
            print("=====================")

        elif user_choice == "4":
            product = choose_product()
            if product is None:
                continue
            product_id, name, price, stock = product
            if stock == 0:
                print(f"{name} is out of stock")
                continue
            quantity = ask_int("Sold quantity: ", minimum=1)
            if quantity > stock:
                print(f"Not enough stock (only {stock} left)")
                continue
            if record_sale(product_id, quantity, price):
                print(f"=== Sold {quantity} x {name}. Total: {quantity * price:,.2f} ===")
                list_product()
            else:
                print("Sale failed: not enough stock")
            print("=====================")

        elif user_choice == "5":
            list_sales()

        elif user_choice == "6":
            print("Exit")
            break

        else:
            print("The choice is invalid")


if __name__ == "__main__":
    main()
