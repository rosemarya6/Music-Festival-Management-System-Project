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
        quantity = int(input("Enter ticket quantity: "))

        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative.")
            return
    except ValueError:
        print("Price and quantity must be valid numbers.")
        return

    cursor.execute(
        "INSERT INTO tickets (name, price, quantity) "
        "VALUES (?, ?, ?)",
        (name, price, quantity)
    )
    
    conn.commit()
    
    print("Ticket " + name + " added successfully.")

# Function to view all tickets
def view_tickets():
    print("\n--- View Tickets ---")
    
    cursor.execute("SELECT * FROM tickets")
    tickets = cursor.fetchall()
    
    if not tickets:
        print("No tickets available.")
    else:
        for ticket in tickets:
            print("--------------------------")
            print(f"Ticket ID: {ticket[0]}")
            print(f"Name: {ticket[1]}")
            print(f"Price: ${ticket[2]:.2f}")
            print(f"Quantity Available: {ticket[3]}")
        print("--------------------------")
        print(f"Total ticket types: {len(tickets)}")
            
# Function to update a ticket
def update_ticket():
    print("\n--- Update Ticket ---")
    
    try:
        ticket_id = int(input("Enter ticket ID to update: "))
        
        cursor.execute(
            "SELECT * FROM tickets WHERE ticket_id = ?",
            (ticket_id,)
        )
        
        ticket = cursor.fetchone()
        
        if ticket:
            name = input("Enter new ticket name: ").strip()
            price = float(input("Enter new ticket price (£): "))
            quantity = int(input("Enter new ticket quantity: "))
            
            if not name or price < 0 or quantity < 0:
                print("Please enter valid ticket details.")
                return
            
            cursor.execute(
                "UPDATE tickets SET name = ?, price = ?, quantity = ? WHERE ticket_id = ?",
                (name, price, quantity, ticket_id)
            )
            
            conn.commit()
            
            print(f"Ticket '{name}' updated successfully.")
            
        else:
            print("Ticket ID not found.")
            
    except ValueError:
        print("Please enter valid details.")

# Function to delete a ticket
def delete_ticket():
    print("\n--- Delete Ticket ---")
    
    try:
        ticket_id = int(input("Enter ticket ID to delete: "))
        
        cursor.execute(
            "SELECT * FROM tickets WHERE ticket_id = ?",
            (ticket_id,)
        )
        
        ticket = cursor.fetchone()
        
        if ticket:
            confirm = input(f"Are you sure you want to delete ticket ID {ticket_id}? (yes/no): ")
            if confirm.lower() == "yes":
                cursor.execute(
                    "DELETE FROM tickets WHERE ticket_id = ?",
                    (ticket_id,)
                )
                conn.commit()
                print("Ticket deleted successfully.")
            else:
                print("Deletion cancelled.")
        else:
            print("Ticket ID not found.")
            
    except ValueError:
        print("Please enter a valid ticket ID.")

# Main menu for ticket management
def ticket_management():
    
    while True:
        print("\n==============================")
        print(" MUSIC FESTIVAL TICKET MANAGEMENT ")
        print("==============================")
        print("1. Add Ticket")
        print("2. View Tickets")
        print("3. Update Ticket")
        print("4. Delete Ticket")
        print("5. Exit")
        
        choice = input("Enter an option (1-5): ")
        
        if choice == "1":
            add_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            update_ticket()
        elif choice == "4":
            delete_ticket()
        elif choice == "5":
            print("Exiting Ticket Management System.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    ticket_management()
    conn.close()
    print("Database connection closed.")