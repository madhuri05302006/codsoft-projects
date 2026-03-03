import json
import os

FILE_NAME = "contacts.json"

# Load contacts from file
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save contacts to file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact():
    contacts = load_contacts()
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()

    if phone in contacts:
        print("Contact with this phone number already exists.")
        return

    contacts[phone] = name
    save_contacts(contacts)
    print("Contact added successfully.")

# View contacts
def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")
    for phone, name in contacts.items():
        print(f"Name: {name} | Phone: {phone}")

# Search contact
def search_contact():
    contacts = load_contacts()
    name_search = input("Enter name to search: ").strip().lower()

    found = False
    for phone, name in contacts.items():
        if name.lower() == name_search:
            print(f"Found: {name} - {phone}")
            found = True

    if not found:
        print("Contact not found.")

# Update contact
def update_contact():
    contacts = load_contacts()
    phone = input("Enter phone number to update: ").strip()

    if phone in contacts:
        new_name = input("Enter new name: ").strip()
        contacts[phone] = new_name
        save_contacts(contacts)
        print("Contact updated.")
    else:
        print("Contact not found.")

# Delete contact
def delete_contact():
    contacts = load_contacts()
    phone = input("Enter phone number to delete: ").strip()

    if phone in contacts:
        del contacts[phone]
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Contact not found.")

# Main Menu
def main():
    while True:
        print("\n--- CONTACT BOOK ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()