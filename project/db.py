import sqlite3

import sqlite3

def init_db():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            amount REAL,
            category TEXT,
            type TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(date, amount, category, ttype):
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('INSERT INTO transactions (date, amount, category, type) VALUES (?, ?, ?, ?)',
              (date, amount, category, ttype))
    conn.commit()
    conn.close()

def get_all_transactions():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('SELECT * FROM transactions')
    rows = c.fetchall()
    conn.close()
    return rows
