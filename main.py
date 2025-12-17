import sqlite3
import pandas as pd

def connect_db():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    return conn, cursor

def create_tables(cursor, conn):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        email TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        client_id INTEGER,
        product_id INTEGER,
        quantity INTEGER NOT NULL,
        sale_date TEXT NOT NULL,
        FOREIGN KEY(client_id) REFERENCES clients(id),
        FOREIGN KEY(product_id) REFERENCES products(id)
    )
    """)
    conn.commit()

def add_client(cursor, conn, name, email):
    cursor.execute(
        "INSERT OR IGNORE INTO clients (name, email) VALUES (?, ?)",
        (name, email)
    )
    conn.commit()

def add_product(cursor, conn, name, price):
    cursor.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (name, price)
    )
    conn.commit()

def record_sale(cursor, conn, client_id, product_id, quantity, sale_date):
    cursor.execute("""
    INSERT INTO sales (client_id, product_id, quantity, sale_date)
    VALUES (?, ?, ?, ?)
    """, (client_id, product_id, quantity, sale_date))
    conn.commit()

def get_sales_report(cursor):
    cursor.execute("""
    SELECT clients.name, products.name, sales.quantity, sales.sale_date
    FROM sales
    JOIN clients ON sales.client_id = clients.id
    JOIN products ON sales.product_id = products.id
    """)
    return cursor.fetchall()

def get_total_sales_per_client(conn):
    query = """
    SELECT clients.name AS client,
           SUM(products.price * sales.quantity) AS total_sales
    FROM sales
    JOIN clients ON sales.client_id = clients.id
    JOIN products ON sales.product_id = products.id
    GROUP BY clients.name
    """
    return pd.read_sql_query(query, conn)

if __name__ == "__main__":
    conn, cursor = connect_db()
    create_tables(cursor, conn)

    # Clients
    add_client(cursor, conn, "Mohammed", "mohammed@gmail.com")
    add_client(cursor, conn, "Meryem", "meryem@hotmail.com")
    add_client(cursor, conn, "Youssef", "youssef@gmail.com")
    add_client(cursor, conn, "Douaa", "douaa@outlook.com")
    add_client(cursor, conn, "Sara", "saraahnous@gmail.com")
    add_client(cursor, conn, "Omar", "omarsimoq@gmail.com")
    add_client(cursor, conn, "Lina", "laprincessa@gmail.com")
    add_client(cursor, conn, "Khalid", "khalouuuud@hotmail.com")
    add_client(cursor, conn, "Nadia", "nadiamasmouma@yahoo.com")
    add_client(cursor, conn, "Rachid", "rachid@gmail.com")
    add_client(cursor, conn, "Imane", "imane@gmail.com")
    add_client(cursor, conn, "Said", "said@gmail.com")
    add_client(cursor, conn, "Fatima", "fatilafleuriste@yahoo.com")
    add_client(cursor, conn, "Adil", "adil@gmail.com")
    add_client(cursor, conn, "Hanae", "hanan@gmail.com")

    # Produits
    add_product(cursor, conn, "Laptop", 1200)
    add_product(cursor, conn, "Smartphone", 800)
    add_product(cursor, conn, "Tablet", 400)
    add_product(cursor, conn, "Headphones", 150)
    add_product(cursor, conn, "Smartwatch", 200)
    add_product(cursor, conn, "Camera", 500)
    add_product(cursor, conn, "Printer", 250)
    add_product(cursor, conn, "Monitor", 300)
    add_product(cursor, conn, "Keyboard", 100)
    add_product(cursor, conn, "Mouse", 50)
    add_product(cursor, conn, "External Hard Drive", 150)
    add_product(cursor, conn, "USB Flash Drive", 30)
    add_product(cursor, conn, "Speakers", 120)
    add_product(cursor, conn, "Router", 80)
    add_product(cursor, conn, "Webcam", 90)
    add_product(cursor, conn, "Microphone", 110)
    add_product(cursor, conn, "Projector", 600)
    add_product(cursor, conn, "Gaming Console", 400)
    add_product(cursor, conn, "VR Headset", 350)
    add_product(cursor, conn, "Smart Home Hub", 180)
    add_product(cursor, conn, "E-Reader", 130)
    add_product(cursor, conn, "Fitness Tracker", 70)
    add_product(cursor, conn, "Drone", 900)
    add_product(cursor, conn, "3D Printer", 1500)


    # Ventes
    record_sale(cursor, conn, 1, 1, 2, "2025-02-01")
    record_sale(cursor, conn, 2, 2, 1, "2025-03-02")
    record_sale(cursor, conn, 3, 3, 3, "2025-05-23")
    record_sale(cursor, conn, 1, 2, 1, "2025-06-15")
    record_sale(cursor, conn, 4, 1, 1, "2025-07-30")
    record_sale(cursor, conn, 2, 3, 2, "2025-08-10")
    record_sale(cursor, conn, 5, 4, 1, "2025-09-05")
    record_sale(cursor, conn, 6, 5, 2, "2025-10-12")
    record_sale(cursor, conn, 7, 6, 1, "2025-11-20")
    record_sale(cursor, conn, 8, 7, 3, "2025-12-25")
    record_sale(cursor, conn, 9, 8, 1, "2025-12-30")
    record_sale(cursor, conn, 10, 9, 2, "2026-01-15")
    record_sale(cursor, conn, 11, 10, 1, "2026-02-18")
    record_sale(cursor, conn, 12, 11, 4, "2026-03-22")
    record_sale(cursor, conn, 13, 12, 2, "2026-04-27")
    record_sale(cursor, conn, 14, 13, 1, "2026-05-30")
    record_sale(cursor, conn, 15, 14, 3, "2026-06-10")

    
import matplotlib.pyplot as plt

def save_sales_image(df):
    fig, ax = plt.subplots()
    ax.axis('off')
    ax.table(
        cellText=df.values,
        colLabels=df.columns,
        loc='center'
    )
    plt.savefig("sales_report.png", bbox_inches='tight')
    plt.close()

df = get_total_sales_per_client(conn)
save_sales_image(df)
conn.close()