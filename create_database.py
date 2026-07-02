import os
import sqlite3
import pandas as pd

os.makedirs("database", exist_ok=True)

DB_PATH = "database/customer_segmentation.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("DROP TABLE IF EXISTS payments;")
cursor.execute("DROP TABLE IF EXISTS orders;")
cursor.execute("DROP TABLE IF EXISTS customers;")

cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    email TEXT,
    city TEXT,
    state TEXT,
    signup_date DATE
);
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    order_amount REAL,
    order_status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
""")

cursor.execute("""
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    payment_method TEXT,
    payment_status TEXT,
    payment_amount REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);
""")

csv_files = {
    "customers": "data/customers.csv",
    "orders": "data/orders.csv",
    "payments": "data/payments.csv"
}

for table, file_path in csv_files.items():
    df = pd.read_csv(file_path)
    df.to_sql(table, conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("Customer segmentation SQLite database created successfully.")