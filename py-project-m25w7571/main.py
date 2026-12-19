from datetime import datetime

# pet class
class Pet:  
    # pet object constructor
    def __init__(self, pet_id, pet_name, species, age_months, friendliness, ready_for_home): # create a pet object 
        self.pet_id = pet_id
        self.pet_name = pet_name
        self.species = species
        if 2 <= age_months <= 180:
            self._age_months = age_months
        else:
            raise ValueError("Age must be between 2 and 180 months.")
        self.friendliness = friendliness
        self.ready_for_home = ready_for_home

    # getter method
    def get_age_months(self):
        return self._age_months
    
    # setter method
    def set_age_months(self, new_age_months):
        if 2 <= new_age_months <= 180 :
            self._age_months = new_age_months
        else:
            raise ValueError("Age in months must be between 2 and 180.")
        
    # string representation of the object
    def __str__(self):
        return (
            f"ID: {self.pet_id} | "
            f"Name: {self.pet_name} | "
            f"Species: {self.species} | "
            f"Age: {self._age_months} months | "
            f"Friendliness: {self.friendliness} | "
            f"Ready for Home: {self.ready_for_home}"
        )
    
#pet1 = Pet(1, "Rocky", "Dog", 122, 5, True)  # create a pet object with id 1 and name Rocky
#pet1.set_age_months(150)
#print(pet1.pet_id, ) 
#print(pet1.pet_name)
#print(pet1.species)
# print(pet1.age_months)
#print(pet1.friendliness)
#print(pet1.ready_for_home)
#print(pet1.get_age_months())  # call the get_age_months method to get the age of the pet in months
#print(f"New age: {pet1.get_age_months()}")
#print(pet1)

# foster pet class that inherits from pet class 
class FosterPet(Pet):
    def __init__(self, pet_id, pet_name, species,
                 age_months, friendliness, ready_for_home,
                 foster_weeks):
        
        super().__init__(pet_id, pet_name, species,
                         age_months, friendliness, ready_for_home)
        
        self.foster_weeks = foster_weeks

    # string representation of the object
# String representation of the object
    def __str__(self):
        return super().__str__() + f" | Foster Period: {self.foster_weeks} weeks"

#foster1 = FosterPet(1, "Rocky", "Dog", 122, 3.3, True, 2)
#print(foster1)
#print(foster1.foster_weeks)

# visit class

class Visit:
    def __init__(self, visit_id, pet_id, visitor_name, visitors, visit_date, message):
        self.visit_id = visit_id
        self.pet_id = pet_id

        # Validate visitor name
        visitor_name = visitor_name.strip()
        if 2 <= len(visitor_name) <= 40:
            self.visitor_name = visitor_name
        else:
            raise ValueError("Visitor name must be 2-40 characters.")

        # Validate number of visitors
        if 1 <= visitors <= 6:
            self.visitors = visitors
        else:
            raise ValueError("Visitors must be between 1 and 6.")

        # Validate visit date
        try:
            datetime.strptime(visit_date, "%Y-%m-%d")
            self.visit_date = visit_date
        except ValueError:
            raise ValueError("Invalid date. Use YYYY-MM-DD format.")

        # Validate message
        if len(message) <= 100:
            self.message = message
        else:
            raise ValueError("Message cannot exceed 100 characters.")

    # String representation of the object
    def __str__(self):
        return (
            f"Visitor: {self.visitor_name} | "
            f"Date: {self.visit_date} | "
            f"Visitors: {self.visitors} | "
            f"Message: {self.message}"
        )

        
    # String representation of the object
    def __str__(self):
        return (
            f"Visitor: {self.visitor_name} | "
            f"Date: {self.visit_date} | "
            f"Visitors: {self.visitors} | "
            f"Message: {self.message}"
        )

# visit1 = Visit(1, 4, "Kai Silva", 3, "2027-01-30", "We have a garden")
#print(visit1.visitor_name)
#print(visit1.visit_date)
#print(visit1)

# show all pets function
def show_all_pets():
    print("\n--- All Pets ---")
    for pet in pets:
        print(pet)

# find pet by id function
def find_pet_by_id(pet_id):
    for pet in pets:
        if pet.pet_id == pet_id:
            return pet
    return None

# Find the next available pet ID
def get_next_pet_id():
    if not pets:
        return 1
    return max(pet.pet_id for pet in pets) + 1

# Add a new pet function
def add_new_pet():
    print("\n--- Add New Pet ---")
    pet_id = get_next_pet_id()
    print("New Pet ID:", pet_id)
    pet_name = input("Enter pet name: ")
    species = input("Enter species: ")
    age_months = int(input("Enter age in months: "))
    friendliness = float(input("Enter friendliness level: "))
    ready = input("Ready for home? (yes/no): ").lower()
    ready_for_home = ready == "yes"

    # Create a new pet object
    new_pet = Pet(pet_id, pet_name, species, age_months, friendliness, ready_for_home)
    pets.append(new_pet)
    print("New pet added successfully!")

# update pet age function
def update_pet_age(pet_id, new_age):
    print("\n--- Update Pet Age ---")
    pet = find_pet_by_id(pet_id)
    if pet is not None:
        pet.set_age_months(new_age)
        print("Pet age updated successfully!")
    else:
        print("Pet not found!")

# Find the next available visit ID
def get_next_visit_id():
    if not visits:
        return 1
    return max(visit.visit_id for visit in visits) + 1

# Add a new visit function
def add_new_visit():
    visit_id = get_next_visit_id()
    print("New Visit ID:", visit_id)

    try:
        pet_id = int(input("Enter Pet ID: "))

        pet = find_pet_by_id(pet_id)
        if pet is None:
            print("Pet not found!")
            return

        visitor_name = input("Enter visitor name: ")
        visitors = int(input("Enter number of visitors: "))
        visit_date = input("Enter visit date (YYYY-MM-DD): ")
        message = input("Enter message: ")

        # Create a new visit object
        new_visit = Visit(
            visit_id,
            pet_id,
            visitor_name,
            visitors,
            visit_date,
            message
        )

        visits.append(new_visit)
        print("New visit added successfully!")

    except ValueError as error:
        print("Invalid input:", error)

# Show visits of a selected pet
def show_all_visits(pet_id):
    print("\n--- Show Visits for Pet ID:", pet_id, "---")
    found = False
    for visit in visits:
        if visit.pet_id == pet_id:
            print(visit)
            found = True
    if not found:
        print("No visits found!")

# Search pets by name
def search_pet_by_name():
    print("\n--- Search Pet by Name ---")
    name = input("Enter pet name to search: ").strip().lower()

    if name == "":
        print("Pet name cannot be empty!")
        return

    found = False
    for pet in pets:
        if name in pet.pet_name.lower():
            print(pet)
            found = True

    if not found:
        print("No pets found!")

# Filter pets by species
def filter_pets_by_species():
    print("\n--- Filter Pets by Species ---")
    species = input("Enter species (Dog, Cat, Rabbit, Bird): ").strip().lower()
    found = False
    for pet in pets:
        if pet.species.lower() == species:
            print(pet)
            found = True
    if not found:
        print("No pets found in this species.")

# Delete a pet
def delete_pet():
    print("\n--- Delete Pet ---")
    pet_id = int(input("Enter Pet ID to delete: "))
    pet = find_pet_by_id(pet_id)
    if pet is None:
        print("Pet not found!")
        return
    print("Pet found:")
    print(pet)
    confirm = input("Are you sure you want to delete this pet? (yes/no): ").lower()
    if confirm == "yes":
        pets.remove(pet)
        # Delete visits related to this pet
        visits[:] = [
            visit for visit in visits
            if visit.pet_id != pet_id
        ]
        print("Pet deleted successfully!")
    else:
        print("Delete cancelled.")

# Export pet report to a text file
def export_pet_report():
    with open("report.txt", "w") as file:
        # Write all pet details
        for pet in pets:
            file.write(str(pet) + "\n")
        # Write total number of pets
        file.write(f"\nTotal Pets: {len(pets)}\n")
    print("Report saved to report.txt.")

# create pet and foster pet objects
rocky = FosterPet(1, "Rocky", "Dog", 122, 3.3, True, 2)
snowball = FosterPet(2, "Snowball", "Rabbit", 60, 1.5, False, 12)
piko = Pet(3, "Piko", "Bird", 89, 3.9, True)
mochi = Pet(4, "Mochi", "Cat", 13, 3.6, False)
luna = Pet(5, "Luna", "Cat", 60, 4.2, True)

# create a list of pets
pets = [rocky, snowball, piko, mochi, luna]

# create visit objects
visit1 = Visit(1, 4, "Kai Silva", 3, "2027-01-30", "We have a garden")
visit2 = Visit(2, 1, "Fatima Yamada", 4, "2027-01-31", "")

# create a list of visits
visits = [visit1, visit2]

# menu
while True:
    print("\n===== HAPPY PAWS PET SHELTER =====")
    print("1. View All Pets")
    print("2. Show Pet by ID")
    print("3. Add New Pet")
    print("4. Update Pet Age")
    print("5. View Visits of a Pet")
    print("6. Add New Visit")
    print("7. Search Pet by Name")
    print("8. Filter Pets by Species")
    print("9. Delete Pet")
    print("10. Export Pet Report")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "0":
        print("Thank you for visiting Happy Paws Pet Shelter!")
        break

    if choice == "1":
        #for pet in pets:
            #print(pet)
        show_all_pets()

    elif choice == "2":
        print("\n--- Find Pet by ID ---")
        search_id = int(input("Enter Pet ID: "))
        pet = find_pet_by_id(search_id)

        if pet is not None:
            print(pet)
        else:
            print("Pet not found!")

    elif choice == "3":
        add_new_pet()

    elif choice == "4":
        pet_id = int(input("Enter Pet ID: "))
        new_age = int(input("Enter new age in months: "))

        update_pet_age(pet_id, new_age)

    elif choice == "5":
        pet_id = int(input("Enter Pet ID: "))
        show_all_visits(pet_id)

    elif choice == "6":
        add_new_visit()

    elif choice == "7":
        search_pet_by_name()

    elif choice == "8":
        filter_pets_by_species()

    elif choice == "9":
        delete_pet()

    elif choice == "10":
        export_pet_report()

    else:
        print("Invalid choice! Please enter a number from 0 to 10.")