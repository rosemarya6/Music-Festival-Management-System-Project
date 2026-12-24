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
