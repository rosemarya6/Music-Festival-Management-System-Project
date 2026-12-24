
# Performer Management System

# Dictionary to store performer records
performers = {}

# Unique ID for each performer
next_id = 1

#1 Add a performer
def add_performer():
    global next_id
    
    print("\n--- Add Performer ---")
    
    name = input("Enter performer name: ")
    genre = input("Enter music genre: ")
    contact = input("Enter contact details: ")

    performers[next_id] = {
        "name": name,
        "genre": genre,
        "contact": contact
    }


    print(f"\nPerformer '{name}' added successfully!")
    print(f"Performer ID: {next_id}")

    next_id += 1
    
#2 View all performers
def view_performers():
    print("\n--- View Performers ---")
    
    if len(performers) == 0:
        print("No performers currently stored.")

    else:
        for performer_id, details in performers.items():

            print(f"\nPerformer ID: {performer_id}")
            print(f"Name: {details['name']}")
            print(f"Genre: {details['genre']}")
            print(f"Contact: {details['contact']}")
            
#3 Update a performer
def update_performer():
    print("\n--- Update Performer ---")

    performer_id = input("Enter performer ID to update: ")

    if not performer_id.isdigit():
        print("Please enter a valid ID.")
        return

    performer_id = int(performer_id)

    if performer_id not in performers:
        print("Performer not found.")
        return

    print(f"\nUpdating performer with ID: {performer_id}")

    name = input("Enter new name (or press Enter to keep current): ")
    genre = input("Enter new genre (or press Enter to keep current): ")
    contact = input("Enter new contact details (or press Enter to keep current): ")

    if name:
        performers[performer_id]["name"] = name
    if genre:
        performers[performer_id]["genre"] = genre
    if contact:
        performers[performer_id]["contact"] = contact

    print(f"\nPerformer with ID {performer_id} updated successfully!")
    
#4 Delete a performer
def delete_performer():
    print("\n--- Delete Performer ---")

    performer_id = input("Enter performer ID to delete: ")

    if not performer_id.isdigit():
        print("Please enter a valid ID.")
        return

    performer_id = int(performer_id)

    if performer_id in performers:
        del performers[performer_id]
        print(f"\nPerformer with ID {performer_id} deleted successfully!")
    else:
        print("Performer not found.")
        
# 5. Main menu
def main_menu():
    while True:
        print("\n--- Performer Management System ---")
        print("1. Add Performer")
        print("2. View Performers")
        print("3. Update Performer")
        print("4. Delete Performer")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_performer()
        elif choice == "2":
            view_performers()
        elif choice == "3":
            update_performer()
        elif choice == "4":
            delete_performer()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid option. Please try again.")
            
# Run the program
if __name__ == "__main__":
    main_menu() 