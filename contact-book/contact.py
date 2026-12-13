import json
import os


FILE_NAME = "contacts.json"


def _is_valid_contact_list(contacts):
    return isinstance(contacts, list) and all(
        isinstance(contact, dict)
        and isinstance(contact.get("name"), str)
        and isinstance(contact.get("phone"), str)
        for contact in contacts
    )


def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            contacts = json.load(file)
    except (OSError, UnicodeError, json.JSONDecodeError):
        print("Could not load saved contacts. Starting with an empty contact book.")
        return []

    if not _is_valid_contact_list(contacts):
        print("Saved contact data is invalid. Starting with an empty contact book.")
        return []

    return contacts


def save_contacts(contacts):
    if not _is_valid_contact_list(contacts):
        print("Could not save contacts: contact data is invalid.")
        return False

    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4)
    except (OSError, TypeError, ValueError) as error:
        print(f"Could not save contacts: {error}")
        return False

    return True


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



def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(
            f"{index}. {contact['name']} - "
            f"{contact['phone']}"
        )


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


def main():
    contacts = load_contacts()

    try:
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
    except EOFError:
        print("\nNo more input. Goodbye!")


if __name__ == "__main__":
    main()
