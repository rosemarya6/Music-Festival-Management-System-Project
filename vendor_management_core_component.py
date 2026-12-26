vendors = {}

#Adding a vendor
def add_vendor():
    name = input("Enter vendor name: ")
    food = input("Enter type of food: ")
    location = input("Enter vendor location: ")
    vendors[name] = {"food": food, "location": location}
    print("Vendor added successfully")
    print("Name", name)
    print("Food", food)
    print("Location", location) 
    
#Deleting a vendor 
def delete_vendor():
    name = input ("Enter vendor name to delete: ")
    if name in vendors:
        del vendors[name]
        print("Vendor deleted successfully.")
        
    else:
        print("Vendor not found.")
        
def view_vendor():
    if len(vendors) == 0:
        print("There are no vendors to view")
    for name in vendors:
        print(name, "|", vendors[name]["food"], "|", vendors[name]["location"])
    
def update_vendor():
    name = input("Enter vendor name")
    if name in vendors:
        vendors[name]["food"] = input("Enter new food type: ")
        vendors[name]["location"] = input("Enter new vendor location: ")
    
    else:
        print("Vendor not found.")
        
        
    
        

              