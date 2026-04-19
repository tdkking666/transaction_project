import sqlite3

def get_connection():
    return sqlite3.connect("transactions.db", timeout=10, check_same_thread=False)

def create_table():
    with get_connection() as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute('''CREATE TABLE IF NOT EXISTS transactions
                     (id INTEGER PRIMARY KEY, 
                     amount REAL, 
                     category TEXT, 
                     transaction_type TEXT, 
                     date TEXT, 
                     note TEXT)''')