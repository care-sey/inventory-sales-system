# Inventory and Sales System

A command-line inventory and sales tracker for a small store, built with Python and SQLite. It keeps track of what is on the shelf, records each sale, and updates the stock automatically.

## Features

- **Add products** with a name, price and starting stock (duplicate names are rejected)
- **List products** with their current price and stock
- **Restock products** when new items arrive
- **Record sales** with an automatic stock update, and a check that blocks selling more than what is in stock
- **List sales** with the date, product name, quantity, price and total
- **Input validation:** letters, negative numbers and empty values are rejected, and the program asks again instead of crashing

## Built with

- Python 3
- SQLite (through Python's built-in `sqlite3` module)

No external libraries are needed.

## How to run

1. Install [Python 3](https://www.python.org/downloads/).
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

   ```
   python main.py
   ```

The database file `shop_inventory.db` is created automatically if it doesn't exist. The repository includes a copy with sample data. Delete it to start with an empty store.

## Menu

```
=== MENU ===
1. Add product
2. List product
3. Restock product
4. Record sale
5. List sales
6. Exit
```

## How it works

The data is stored in two related tables:

| Table | Columns | Purpose |
|---|---|---|
| `products` | `id`, `name`, `price`, `stock` | What the store sells |
| `sales` | `id`, `product_id`, `quantity`, `price_sale`, `sale_date` | One row per sale |

- `sales.product_id` is a **foreign key** that points to `products.id`, so a sale can only be recorded for a product that exists.
- `price_sale` stores the price **at the time of the sale**, so old sales keep their original price if a product's price changes later.
- Recording a sale updates the stock and saves the sale in **one transaction**, so both changes succeed or neither does.
- Listing sales uses a **JOIN** between the two tables to show product names.
- All queries use `?` placeholders, which protects against SQL injection.

## What I practiced

- Designing related tables with primary and foreign keys
- `INSERT`, `SELECT`, `UPDATE` and `JOIN` queries
- Python functions, loops and input validation with `try` / `except`
- Using Git and GitHub to track and publish a project

## Planned improvements

- Sales reports with `SUM` and `GROUP BY` (revenue per product, sales per day)
- CSV export for dashboards in Power BI
- A REST API version with FastAPI

## Author

Kristle Care Viray ([@care-sey](https://github.com/care-sey))