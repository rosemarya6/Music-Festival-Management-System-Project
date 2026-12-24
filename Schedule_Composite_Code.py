
from datetime import datetime

# Global Data
performers = {}
stages = {}
schedule = {}

next_performer_id = 1
next_stage_id = 1
next_schedule_id = 1

#Performer Management

def add_performer():
    global next_performer_id
    name = input("Enter performer name: ")
    genre = input("Enter music genre: ")
    contact = input("Enter contact information: ")
    
    performers[next_performer_id] = {
        'name': name,
        'genre': genre,
        'contact': contact
    }
    
    print("Performer successfull added")
    print("Performer ID:", next_performer_id)
    next_performer_id += 1
    
#viewing performers

def view_performers():
    if not performers:
        print("No performers available.")
        return

    print("\n===== PERFORMERS =====")
    
    for performer_id, details in performers.items():
        print("\nPerformer ID:", performer_id)
        print("Name:", details["name"])
        print("Genre:", details["genre"])
        print("Contact:", details["contact"])
    