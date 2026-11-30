import re

file = 'contacts.txt'

def valid_name(name):
    return re.fullmatch(r"[A-Za-z ]+", name)

def valid_Email(Email):
    return re.fullmatch(r"^[\w\.-]+@[\w\.-]+\.\w+$", Email)


def valid_phoneNumber(phoneNumber):
    return re.fullmatch(r"\d{10}", phoneNumber)

def valid_DOB(DOB):
    return re.fullmatch(r"\d{4}-\d{2}-\d{2}", DOB)


def add_contact():
    name = input("Emter the name: ")
    if not valid_name(name):
        print("invalid name! ")
        return
    
    Email = input("Enter the Email:")
    if not valid_Email(Email):
        print("invalid email! ")
        return
    
    phoneNumber = input("Enter the phoneNumber: ")
    if not valid_phoneNumber(phoneNumber):
        print("invalid phoneNumber! ")
        return
    
    DOB = input("Enter the DOB: ")
    if not valid_DOB(DOB):
        print("invalid DOB! ")
        return
    

    with open(file, 'a') as f:
        f.write(f"{name},{Email},{phoneNumber},{DOB}\n")

        print("contact added successfully! ")

def show_contact():
    try:
        with open(file, "r") as f:
            data = f.readline()
        
    
        if not data:
            print("no contact found.")
            return
        
        for line in data:
            name, Email, phoneNumber, DOB = line.strip().split(",")
            print(f"name: {name} | phoneNumber: {phoneNumber}")

    except fileNotFoundError:
        print("No contact file found.")


def search_contact():
    search = input("Enter name to search: ")

    try:
        with open(file, "r") as f:
            for line in f:
                name, Email, phoneNumber, DOB = line.strip().split(",")
                if name.lower() == search.lower():
                    print("contact found! ")
                    print(f"name: {Name}")
                    print(f"Email: {email}")
                    print(f"phoneNumber: {PhoneNumber}")
                    print(f"DOB: {dob}")
                    return
                
        print("contact not found")

    except FileNotFoundError:
        print("no contact file found")

def delete_contact():
    name_to_delete = input("Enter the name to delete: ")

    try:
        with open(file, "r") as f:
            lines = f.readlines()

        with open(file, "w") as f:
            found = False
            for line in lines:
                name, Email, phoneNumber, DOB = line.strip().split(",")
                if name.lower() != name_to_delete.lower():
                    f.write(line)
                else:
                    found = True


        if found:
            print("contact deleted. ")
        else:
            print("contact not found. ")

    except fileNotFoundError:
        print("no contact file found")

while True:
    print("\n==== contact app ====")
    print("1. show_contact")
    print("2. add_contact")
    print("3. search_contact")
    print("4. delete_contact")
    print("5. exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_contact()
    elif choice == "2":
        add_contact()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting App ")
        break
    else:
        print("invalid choice! ")





            



        
