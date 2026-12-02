#Add, view, edit and delete contacts.
#Store contacts in JSON.
#Search for a contact by name.
  # ===== CONTACT BOOK =====



contacts = []

while True:
    print("===== CONTACT BOOK =====")
    print("\n1. Add contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    
    choice = input("\nChoose an option: ")
    
    if choice == "1":
        def add_contact():
            name = input("Enter contact name: ")
            phone = input("Enter contact phone number: ")
            for contact in contacts:
                if contact["phone"] == phone:
                    print("Number already exists")
                    return
            contacts.append({"name": name, "phone": phone})
            
            print("Contact added.")
        add_contact()
    
    if choice == "2":
        if not contacts:
            print("No contact found.")
        else:
            for contact in contacts:
                print(f"{contact['name']} - {contact['phone']}")
                
    if choice == "3":
        name = input("Search a contact by name: ")
        found = False
        for contact in contacts:
            
            if contact["name"].lower() == name.lower():
                print(f"Name: {contact['name']}")
                found = True    
                break
        if not found:
            print("Contact not found")