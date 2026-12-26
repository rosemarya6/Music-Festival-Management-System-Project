vendors = {}

#1. Adding a vendor
def add_vendor():  
    name = input("Enter vendor name: ")
    
    if name in vendors:
        print("Vendor already exists. Please try again.")
    
    else:
        food = input("Enter type of food: ")
        location = input("Enter vendor location: ")
        
        for vendor in vendors:
            if vendors[vendor]["location"] == location:
                print("This pitch location is already occupied.")
                return
            
        vendors[name] = {"food": food, "location": location}
        
        print("Vendor added successfully")
        print("Name", name)
        print("Food", food)
        print("Location", location) 
    
#2. Deleting a vendor 
def delete_vendor():
    name = input("Enter vendor name: ")
    if name in vendors:
        del vendors[name]
        print("Vendor deleted successfully")
    else:
        print("Vendor not found.")
 
#3. Viewing a vendor       
def view_vendor():
    if len(vendors) == 0:
        print("There are no vendors to view.")
    for name in vendors:
        print(name, "|", vendors[name]["food"], "|", vendors[name]["location"])
        
#4. Updating a vendor
def update_vendor():
    name = input("Enter vendor name to update: ")
    
    if name in vendors:
        new_location = input("Enter a new vendor location: ")
        
        for vendor in vendors:
            if vendors[vendor]["location"] == new_location and vendor != name:
                print("This pitch location is already occupied.")
                return
    
        vendors[name]["food"] = input("Enter a new type of food: ")
        vendors[name]["location"] = new_location
        print("Vendor updated successfully")
    
    else:
        print("Vendor not found")
       
#Main Menu        
while True:
    print("---Vendor Management System---")
    print("1. Add a Vendor")
    print("2. Delete a Vendor")
    print("3. View all Vendors")
    print("4. Update a Vendor")
    print("5. Exit Vendor Management System")
    choice = input("Enter a choice: ")
    if choice == "1":
        add_vendor()
    elif choice == "2":
        delete_vendor()
    elif choice == "3":
        view_vendor()
    elif choice == "4":
        update_vendor()
    elif choice == "5":
        break
    else:
        print("Invalid choice. Please try again.")