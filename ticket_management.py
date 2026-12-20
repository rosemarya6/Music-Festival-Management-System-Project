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

# Function to add a ticket
def add_ticket():
    print("\n--- Add Ticket ---")
    
    name = input("Enter ticket name: ").strip()
    if name == "":
        print("Ticket name cannot be empty.")
        return
    try:
        price = float(input("Enter ticket price: "))
    except ValueError:
        print("Invalid price. Please enter a number.")
        return
    if price < 0:
        print("Price cannot be negative.")
        return
    try:
        quantity = int(input("Enter ticket quantity: "))
    except ValueError:
        print("Invalid quantity. Please enter an integer.")
        return
    if quantity < 0:
        print("Quantity cannot be negative.")
        return
    
    cursor.execute(
        "INSERT INTO tickets (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )
    
    conn.commit()
    
    print("Ticket added successfully.")


add_ticket()
    