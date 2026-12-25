# Music festival Management System
# Ticket Sales Component

import sqlite3

# Connect to existing festival database
conn = sqlite3.connect('festival.db')
cursor = conn.cursor()

# Create sales table
cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    total_price REAL NOT NULL
)
''')

conn.commit()

print("Ticket Sales database connected successfully.")
