contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts[name] = {"phone": phone, "email": email, "address": address}
    print("Contact added!")

def view_contacts():
    if not contacts:
        print("No contacts found")
    else:
        for name, info in contacts.items():
            print(f"\nName: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(contacts[name])
    else:
        print("Contact not found")

def update_contact():
    name = input("Enter name to update: ")
    if name in contacts:
        contacts[name]["phone"] = input("New phone: ")
        contacts[name]["email"] = input("New email: ")
        contacts[name]["address"] = input("New address: ")
        print("Updated successfully")
    else:
        print("Contact not found")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Deleted successfully")
    else:
        print("Contact not found")

while True:
    print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")
    choice = input("Choose: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        break
    else:
        print("Invalid choice")
