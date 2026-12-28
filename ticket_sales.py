# Music festival Management System
# Ticket Sales Component

import sqlite3

# Connect to existing festival database
conn = sqlite3.connect('music_festival.db')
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

# Function to record a ticket sale
def record_sale():
    print("\n--- Record Ticket Sale ---")
    
    try: 
        ticket_id = int(input("Enter ticket ID: ").strip())
        quantity = int(input("Enter quantity sold: ").strip())
        
        cursor.execute(
            "SELECT * FROM tickets WHERE ticket_id = ?",
            (ticket_id,)
        )
        
        ticket = cursor.fetchone()
        
        if ticket:
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                
            elif quantity > ticket[3]:
                print("Insufficient tickets available.")
                
            else:
                total_price = quantity * ticket[2]
                
                cursor.execute(
                    "UPDATE tickets SET quantity = quantity - ? WHERE ticket_id = ?",
                    (quantity, ticket_id)
                )
                
                conn.commit()
                
                cursor.execute(
                    """INSERT INTO sales
                    (ticket_id, quantity, total_price)
                    VALUES (?, ?, ?)""",
                    (ticket_id, quantity, total_price)
                )
                
                conn.commit()
                
                print("Sale recorded successfully!")
                print("Ticket found:", ticket[1])
                print(f"Quantity purchased: {quantity}")
                print(f"Total price: £{total_price:.2f}")
                
                return total_price
                
        else:
            print(f"Ticket ID {ticket_id} not found.")
        
    except ValueError:
        print("Please enter a valid numerical ticket ID and quantity.")

# Function to view all sales
def view_sales():
    print("\n--- VIEW TICKET SALES ---")
    
    cursor.execute("SELECT * FROM sales")
    sales = cursor.fetchall()
    
    if sales:
        for sale in sales:
            print("--------------------------")
            print(f"Sale ID: {sale[0]}")
            print(f"Ticket ID: {sale[1]}")
            print(f"Quantity: {sale[2]}")
            print(f"Total Price: £{sale[3]:.2f}")
            
        print("--------------------------")
        print(f"Total number of sales: {len(sales)}")
            
    else:
        print("No sales recorded yet.")
            
# Function to calculate total revenue
def total_revenue():
    print("\n--- TOTAL SALES REVENUE ---")
    
    cursor.execute("SELECT SUM(total_price) FROM sales")
    revenue = cursor.fetchone()[0]
    
    if revenue is not None:
        print(f"Total Revenue: £{revenue:.2f}")
        return revenue
    else:
        print("No sales recorded yet.")
        return 0
    
# Function to search for a sale by sale ID
def search_sales():
    print("\n--- SEARCH TICKET SALES ---")
    
    try:
        ticket_id = int(input("Enter ticket ID to search: ").strip())
        
        cursor.execute(
            "SELECT * FROM sales WHERE ticket_id = ?",
            (ticket_id,)
        )
        
        sales = cursor.fetchall()
        
        if sales:
            for sale in sales:
                print("--------------------------")
                print(f"Sale ID: {sale[0]}")
                print(f"Ticket ID: {sale[1]}")
                print(f"Quantity: {sale[2]}")
                print(f"Total Price: £{sale[3]:.2f}")
                
            print("--------------------------")
            print(f"Number of sales found: {len(sales)}")
                
        else:
            print(f"No sales found for ticket ID {ticket_id}.")
                
    except ValueError:
        print("Please enter a valid numerical ticket ID.")
        
# Ticket Sales Menu
def ticket_sales_menu():
    while True:
        print("\n==== TICKET SALES MENU ====")
        print("1. Record Ticket Sale")
        print("2. View Ticket Sales")
        print("3. Calculate Total Revenue")
        print("4. Search Ticket Sales")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            record_sale()
        elif choice == '2':
            view_sales()
        elif choice == '3':
            total_revenue()
        elif choice == '4':
            search_sales()
        elif choice == '5':
            print("Exiting Ticket Sales Menu.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
            
if __name__ == "__main__":
    try:
        ticket_sales_menu()
    finally:
        conn.close()