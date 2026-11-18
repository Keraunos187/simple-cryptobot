
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "cryptonex.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS calculation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                coin_id TEXT NOT NULL,
                amount REAL NOT NULL,
                currency TEXT NOT NULL,
                price REAL NOT NULL,
                result REAL NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_history_user
            ON calculation_history(user_id, id DESC)
        """)

def save_calculation(
    user_id: int,
    coin_id: str,
    amount: float,
    currency: str,
    price: float,
    result: float
):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO calculation_history
            (user_id, coin_id, amount, currency, price, result)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            coin_id,
            amount,
            currency,
            price,
            result
        ))


def get_history(user_id: int, limit: int = 10):
    with get_connection() as connection:
        return connection.execute("""
            SELECT *
            FROM calculation_history
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (user_id, limit)).fetchall()


def get_calculation(user_id: int, calculation_id: int):
    with get_connection() as connection:
        return connection.execute("""
            SELECT *
            FROM calculation_history
            WHERE user_id = ? AND id = ?
        """, (user_id, calculation_id)).fetchone()


def clear_history(user_id: int):
    with get_connection() as connection:
        connection.execute("""
            DELETE FROM calculation_history
            WHERE user_id = ?
        """, (user_id,))
