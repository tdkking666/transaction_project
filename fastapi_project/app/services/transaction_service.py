from app.db.database import get_connection

def add_transaction_service(t):
    with get_connection() as conn:
        cursor = conn.execute(
            'INSERT INTO transactions (amount, category, transaction_type, date, note) VALUES (?, ?, ?, ?, ?)',
            (t.amount, t.category, t.transaction_type, t.date, t.note)
        )
        return cursor.lastrowid

def get_all_transactions():
    with get_connection() as conn:
        cursor = conn.execute("SELECT * FROM transactions")
        return [
            {
                "id": row[0],
                "amount": row[1],
                "category": row[2],
                "transaction_type": row[3],
                "date": row[4],
                "note": row[5],
            }
            for row in cursor
        ]

def delete_transaction_service(id):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM transactions WHERE id=?", (id,))
        return cursor.rowcount

def update_transaction_service(id, t):
    with get_connection() as conn:
        cursor = conn.execute('''UPDATE transactions 
                SET amount=?, category=?, transaction_type=?, date=?, note=? 
                WHERE id=?''',
             (t.amount, t.category, t.transaction_type, t.date, t.note, id))
        return cursor.rowcount

def calculate_balance_service():
    with get_connection() as conn:
        income = conn.execute(
            "SELECT SUM(amount) FROM transactions WHERE transaction_type='Income'"
        ).fetchone()[0] or 0

        expense = conn.execute(
            "SELECT SUM(amount) FROM transactions WHERE transaction_type='Expense'"
        ).fetchone()[0] or 0

        return income, expense

def statistics_service():
    with get_connection() as conn:
        cursor = conn.execute(
            "SELECT category, SUM(amount) FROM transactions WHERE transaction_type='Expense' GROUP BY category"
        )
        data = cursor.fetchall()

    if not data:
        return None

    return max(data, key=lambda x: x[1])