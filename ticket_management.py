# Music Festival Management System
# Ticket Management Component

import sqlite3

# Connect to the database
conn = sqlite3.connect('music_festival.db')
cursor = conn.cursor()

print("Ticket Management database connected successfully.")

# Create tickets table
cursor.execute('''
CREATE TABLE IF NOT EXISTS tickets (
    ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL
)
''')

conn.commit()

print("Tickets table created successfully.")