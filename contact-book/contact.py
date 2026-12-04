
import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not load contacts. Starting with an empty list.")
        return []


# Save contacts to JSON
def save_contacts(contacts):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
    except OSError:
        print("Error saving contacts.")


# Add contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter contact phone number: ").strip()

    if not name or not phone:
        print("Name and phone number cannot be empty.")
        return

    for contact in contacts:
        if contact["phone"] == phone:
            print("Number already exists.")
            return

    contacts.append({
        "name": name,
        "phone": phone
    })

    save_contacts(contacts)
    print("Contact added.")


# View contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(
            f"{index}. {contact['name']} - "
            f"{contact['phone']}"
        )


# Search contact
def search_contact(contacts):
    print("\n1. Search by name")
    print("2. Search by phone")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        search_value = input("Enter name: ").strip().lower()
        key = "name"

    elif choice == "2":
        search_value = input("Enter phone: ").strip()
        key = "phone"

    else:
        print("Invalid search option.")
        return

    found = False

    for contact in contacts:
        if contact[key].lower() == search_value:
            print(
                f"Name: {contact['name']}, "
                f"Phone: {contact['phone']}"
            )
            found = True

    if not found:
        print("Contact not found.")


# Update contact
def update_contact(contacts):
    name = input("Enter name of contact to update: ").strip()

    found = False

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            new_name = input("Enter new name: ").strip()
            new_phone = input("Enter new phone: ").strip()

            if not new_name or not new_phone:
                print("Name and phone cannot be empty.")
                return

            duplicate = any(
                item["phone"] == new_phone and item is not contact
                for item in contacts
            )

            if duplicate:
                print("That phone number already exists.")
                return

            contact["name"] = new_name
            contact["phone"] = new_phone

            save_contacts(contacts)
            print("Contact updated.")
            found = True
            break

    if not found:
        print("Contact not found.")


# Delete contact
def delete_contact(contacts):
    name = input("Enter name of contact to delete: ").strip()

    found = False

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            contacts.remove(contact)
            save_contacts(contacts)

            print("Contact deleted.")
            found = True
            break

    if not found:
        print("Contact not found.")


# Main application
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
