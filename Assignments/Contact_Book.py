
# Contact Book Using Dictionary

contacts = {}


def add_contact():
    name = input("Enter contact name: ").strip().title()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone number cannot be empty.")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    contacts[name] = phone
    print("Contact added successfully!")


def search_contact():
    name = input("Enter name to search: ").strip().title()

    if name in contacts:
        print("\nContact Found!")
        print("Name:", name)
        print("Phone:", contacts[name])
    else:
        print("Contact not found!")


def update_contact():
    name = input("Enter name to update: ").strip().title()

    if name in contacts:
        new_phone = input("Enter new phone number: ").strip()

        if new_phone:
            contacts[name] = new_phone
            print("Contact updated successfully!")
        else:
            print("Phone number cannot be empty.")
    else:
        print("Contact not found!")


def delete_contact():
    name = input("Enter name to delete: ").strip().title()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


def display_contacts():
    if not contacts:
        print("Contact book is empty.")
        return

    print("\n====== ALL CONTACTS ======")

    for name, phone in contacts.items():
        print("Name:", name, "| Phone:", phone)


def main():
    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            update_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            display_contacts()

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Enter 1 to 6.")


if __name__ == "__main__":
    main()
