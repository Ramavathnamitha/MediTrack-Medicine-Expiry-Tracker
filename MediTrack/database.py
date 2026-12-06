import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("meditrack.db")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS medicines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                batch_number TEXT NOT NULL,
                category TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity >= 0),
                price REAL NOT NULL CHECK(price >= 0),
                expiry_date TEXT NOT NULL,
                supplier TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()


def get_all_medicines():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM medicines ORDER BY expiry_date ASC, name ASC"
        ).fetchall()


def get_medicine(medicine_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM medicines WHERE id = ?", (medicine_id,)
        ).fetchone()


def add_medicine(data):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO medicines
            (name, batch_number, category, quantity, price, expiry_date, supplier)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"], data["batch_number"], data["category"],
            data["quantity"], data["price"], data["expiry_date"],
            data["supplier"]
        ))
        connection.commit()


def update_medicine(medicine_id, data):
    with get_connection() as connection:
        connection.execute("""
            UPDATE medicines
            SET name = ?, batch_number = ?, category = ?, quantity = ?,
                price = ?, expiry_date = ?, supplier = ?
            WHERE id = ?
        """, (
            data["name"], data["batch_number"], data["category"],
            data["quantity"], data["price"], data["expiry_date"],
            data["supplier"], medicine_id
        ))
        connection.commit()


def delete_medicine(medicine_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM medicines WHERE id = ?", (medicine_id,)
        )
        connection.commit()
