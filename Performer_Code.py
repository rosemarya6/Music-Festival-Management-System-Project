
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