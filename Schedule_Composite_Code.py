
from datetime import datetime

# Global Data
performers = {}
stages = {}
schedule = {}

next_performer_id = 1
next_stage_id = 1
next_schedule_id = 1

# Performer Management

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
    
    print("Performer successfully added")
    print("Performer ID:", next_performer_id)
    next_performer_id += 1
    
# viewing performers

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
        
# Updating performers

def update_performer():
    
    view_performers()
    
    try:
        performer_id = int(input("Enter performer ID to update: "))
        
    except ValueError:
        print("Invalid input. Please enter a valid performer ID.")
        return
    
    if performer_id not in performers:
        print("Performer not found.")
        return
    
    if performer_id in performers:
        
        performers[performer_id]["name"] = input("Enter new name (leave blank to keep current): ") or performers[performer_id]["name"]
        performers[performer_id]["genre"] = input("Enter new genre (leave blank to keep current): ") or performers[performer_id]["genre"]
        performers[performer_id]["contact"] = input("Enter new contact information (leave blank to keep current): ") or performers[performer_id]["contact"]
        
        print("Performer updated successfully.")
        
# Deleting performers
    
def delete_performer():
    
    view_performers()
    
    try:
        performer_id = int(input("Enter performer ID to delete: "))
        
    except ValueError:
        print("Invalid input. Please enter a valid performer ID.")
        return
    
    if performer_id in performers:

        # prevent deletion if performer is scheduled
        for performance in schedule.values():
            if performance["performer_id"] == performer_id:
                print("Cannot delete performer. They are scheduled for a performance.")
                return

        del performers[performer_id]
        print("Performer deleted successfully.")

    else:
        print("Performer not found.")
        
# Stage Management

def add_stage():
    global next_stage_id
    
    stage_name = input("Enter stage name: ")
    
    try:
        capacity = int(input("Enter stage capacity: "))
        
        if capacity <= 0:
            print("Capacity must be greater than 0.")
            return
        
    except ValueError:
        print("Invalid input. Please enter a valid number for capacity.")
        return
    
    location = input("Enter stage location: ")
    
    stages[next_stage_id] = {
        "stage_name": stage_name,
        "capacity": capacity,
        "location": location
    }
    
    print("Stage successfully added")
    print("Stage ID:", next_stage_id)
    
    next_stage_id += 1
    
# Viewing stages

def view_stages():
    
    if not stages:
        print("No stages available.")
        return

    print("\n===== STAGES =====")
    
    for stage_id, details in stages.items():
        print("\nStage ID:", stage_id)
        print("Stage Name:", details["stage_name"])
        print("Capacity:", details["capacity"])
        print("Location:", details["location"])
        
# Updating stages

def update_stage():
    
    view_stages()
    
    try:
        stage_id = int(input("\nEnter stage ID to update: "))
        
    except ValueError:
        print("Invalid ID. Please enter a valid stage ID.")
        return
    
    if stage_id in stages:
        
        stage_name = input("Enter new stage name (leave blank to keep current): ")
        
        try:
            capacity = int(input("Enter new capacity (leave blank to keep current): ") or stages[stage_id]["capacity"])
             
            if capacity <= 0:
                print("Capacity must be greater than 0.")
                return
            
        except ValueError:
            print("Invalid input. Please enter a valid number for capacity.")
            return
        
        location = input("Enter new location (leave blank to keep current): ")
        
        stages[stage_id] = {
            "stage_name": stage_name or stages[stage_id]["stage_name"],
            "capacity": capacity,
            "location": location or stages[stage_id]["location"]
        }
        
        print("Stage updated successfully.")
        
    else:
        print("Stage not found.")
        
# Deleting stages

def delete_stage():
    
    view_stages()
    
    try:
        stage_id = int(input("\nEnter stage ID to delete: "))
  
    except ValueError:
            print("Invalid ID. Please enter a valid stage ID.")
            return
        
    if stage_id in stages:

        # prevent deletion if stage is scheduled
        for performance in schedule.values():
            if performance["stage_id"] == stage_id:
                print("Cannot delete stage. It is scheduled for a performance.")
                return

        del stages[stage_id]
        print("Stage deleted successfully.")
        
    else:
        print("Stage not found.")
        
# Scheduling Performances

def check_conflicts(performer_id, stage_id, date, start_time, end_time):

    start = datetime.strptime(start_time, "%H:%M")
    end = datetime.strptime(end_time, "%H:%M")

    if end <= start:
        return ["End time must be after start time."]

    conflicts = []

    for performance in schedule.values():

        if performance["date"] != date:
            continue

        existing_start = datetime.strptime(
            performance["start_time"], "%H:%M"
        )

        existing_end = datetime.strptime(
            performance["end_time"], "%H:%M"
        )

        # Check if performance times overlap
        overlap = start < existing_end and end > existing_start

        if overlap:

            if performance["performer_id"] == performer_id:
                conflicts.append("Performer is already booked.")

            if performance["stage_id"] == stage_id:
                conflicts.append("Stage is already occupied.")

    return conflicts

# Scheduling a performance

def add_performance():
    global next_schedule_id

    if not performers:
        print("No performers available. Please add performers first.")
        return

    if not stages:
        print("No stages available. Please add stages first.")
        return

    print("\n===== AVAILABLE PERFORMERS =====")
    view_performers()
    
    print("\n===== AVAILABLE STAGES =====")
    view_stages()
    
    try:
        performer_id = int(input("\nEnter performer ID to schedule: "))
        stage_id = int(input("Enter stage ID for the performance: "))
        
    except ValueError:
        print("Invalid input. Please enter valid IDs.")
        return
    
    if performer_id not in performers:
        print("Performer does not exist. Please add the performer first.")
        return

    if stage_id not in stages:
        print("Stage does not exist. Please add the stage first.")
        return
    
    date = input("Enter performance date (YYYY-MM-DD): ")
    start_time = input("Enter start time (HH:MM): ")
    end_time = input("Enter end time (HH:MM): ")
    
# Validate date and time formats
    try:
        datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(start_time, "%H:%M")
        datetime.strptime(end_time, "%H:%M")
    
    except ValueError:
        print("Invalid date or time format. Please use the specified formats.")
        return
    
    if end_time <= start_time:
        print("End time must be after start time.")
        return

    # Check for scheduling conflicts
    conflicts = check_conflicts(
        performer_id,
        stage_id,
        date,
        start_time,
        end_time
    )
    
        # Check for scheduling conflicts
    conflicts = check_conflicts(
        performer_id,
        stage_id,
        date,
        start_time,
        end_time
    )

    if conflicts:
        print("\nScheduling conflicts detected:")

        for conflict in conflicts:
            print("-", conflict)

        return

    # Store the performance in the schedule
    schedule[next_schedule_id] = {
        "performer_id": performer_id,
        "stage_id": stage_id,
        "date": date,
        "start_time": start_time,
        "end_time": end_time
    }

    print("\nPerformance scheduled successfully.")
    print("Schedule ID:", next_schedule_id)

    next_schedule_id += 1
    
# Viewing the schedule

def view_schedule():
    
    if not schedule:
        print("No performances scheduled.")
        return

    print("\n===== PERFORMANCESCHEDULE =====")
    
    # Sort performances by date and start time
    sorted_schedule = sorted(
        schedule.items(),
        key=lambda item: (
            item[1]["date"],
            item[1]["start_time"]       
        )
    )
    
    for performance_id, details in sorted_schedule:
        
        performer_details = performers[details["performer_id"]]
        stage_details = stages[details["stage_id"]]
        
        print("\nSchedule ID:", performance_id)
        print("Performer:", performer_details["name"])
        print("Genre:", performer_details["genre"])
        print("Stage:", stage_details["stage_name"])
        print("Capacity:", stage_details["capacity"])
        print("Location:", stage_details["location"])
        print("Date:", details["date"])
        print("Start Time:", details["start_time"])
        print("End Time:", details["end_time"])
        
        print("-----------------------------")
        
# deleting a scheduled performance

def remove_performance():
    
    view_schedule()
    
    if not schedule:
        return
    
    try:
        performance_id = int(input("\nEnter schedule ID to remove: "))
        
    except ValueError:
        print("Invalid input. Please enter a valid schedule ID.")
        return
    
    if performance_id in schedule:
        
        del schedule[performance_id]
        
        print("Performance removed successfully.")
        
    else:
        print("Schedule ID not found.")
        
# Main Menu

def main_menu():
    
    while True:
        
        print("\n================================")
        print("       EVENT MANAGEMENT SYSTEM")
        print("================================")
        
        print("1. Performer Management")
        print("2. Stage Management")
        print("3. Schedule Performances")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        #Performer Menu
        if choice == "1":
        
            while True:
        
                print("\n===== PERFORMER MANAGEMENT =====")
                print("1. Add Performer")
                print("2. View Performers")
                print("3. Update Performer")
                print("4. Delete Performer")
                print("5. Back to Main Menu")
        
                option = input("Enter choice: ")
        
                if option == "1":
                    add_performer()
        
                elif option == "2":
                    view_performers()
        
                elif option == "3":
                    update_performer()
        
                elif option == "4":
                    delete_performer()
        
                elif option == "5":
                    break
        
                else:
                    print("Invalid choice.")
                    
        # Stage Menu
        elif choice == "2":
        
            while True:
        
                print("\n===== STAGE MANAGEMENT =====")
                print("1. Add Stage")
                print("2. View Stages")
                print("3. Update Stage")
                print("4. Delete Stage")
                print("5. Back to Main Menu")
        
                option = input("Enter choice: ")
        
                if option == "1":
                    add_stage()
        
                elif option == "2":
                    view_stages()
        
                elif option == "3":
                    update_stage()
        
                elif option == "4":
                    delete_stage()
        
                elif option == "5":
                    break
        
                else:
                    print("Invalid choice.")
                    
        # Schedule Menu
        elif choice == "3":
        
            while True:
        
                print("\n===== SCHEDULE PERFORMANCES =====")
                print("1. Add Performance")
                print("2. View Schedule")
                print("3. Remove Performance")
                print("4. Back to Main Menu")
        
                option = input("Enter choice: ")
        
                if option == "1":
                    add_performance()
        
                elif option == "2":
                    view_schedule()
        
                elif option == "3":
                    remove_performance()
        
                elif option == "4":
                    break
        
                else:
                    print("Invalid choice.")
                    
        elif choice == "4":
            print("Exiting the program.")
            break
        
        else:
            print("Invalid choice. Please select a valid option.")
            
#Run Program
if __name__ == "__main__":
    main_menu()
