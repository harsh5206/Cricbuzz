import sqlite3
from contextlib import contextmanager

DB_PATH = './notebooks/cricket.db'

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()
