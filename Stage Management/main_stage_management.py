from stage_management import (
    add_stage, view_stages, update_stage, delete_stage
)

stages = []

def display_menu():
    print("\n---------------------------------------")
    print("--- Music Festival Stage Management ---")
    print("---------------------------------------")
    print("1. Add Stage")
    print("2. View Stages")
    print("3. Update Stage")
    print("4. Delete Stage")
    print("5. Exit")
    print("---------------------------------------")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            print("\n--- Add a Stage ---")

            name = input("Enter stage name: ")

            try:
                capacity = int(input("Enter stage capacity: "))
                location = input("Enter stage location: ")

                add_stage(stages, name, capacity, location)
                print("Stage added successfully!")

            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            print("\n--- View Stages ---")

            all_stages = view_stages(stages)

            if not all_stages:
                print("No stages have been added yet.")

            else:
                for stage in all_stages:
                    print("-----------------------")
                    print("Stage Name:", stage["name"])
                    print("Capacity:", stage["capacity"])
                    print("Location:", stage["location"])
                    print("-----------------------")

        elif choice == "3":
            print("\n--- Update a Stage ---")

            name = input("Enter the name of the stage to update: ")

            try:
                new_capacity = int(input("Enter the new capacity: "))
                new_location = input("Enter the new location: ")

                update_stage(stages, name, new_capacity, new_location)
                print("Stage updated successfully!")

            except ValueError as e:
                print("Error:", e)

        elif choice == "4":
            print("\n--- Delete a Stage ---")

            name = input("Enter the name of the stage to delete: ")

            try:
                delete_stage(stages, name)
                print("Stage deleted successfully!")

            except ValueError as e:
                print("Error:", e)

        elif choice == "5":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid option. Please select 1-5.")

if __name__ == "__main__":
    main()