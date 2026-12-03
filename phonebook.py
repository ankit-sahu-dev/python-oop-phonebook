class Contact:
    def __init__(self):
        self.contacts = {}
        
    def add_contact(self, name, phone):
        if name in self.contacts:
            print("Contact already exists!")
            
        elif self.validate_phone(phone):
             self.contacts[name] = phone
             print("Contact added successfully! ")
        else:
            print("Invalid phone number! ")
        
    def display_contacts(self):
        if len(self.contacts) == 0:
            print("No contact found")
        else:
            for name, phone in self.contacts.items():
                print(f"Name: {name}")
                print(f'Phone: {phone}')
                
    def search_contact(self, name):
        if name in self.contacts:
            print(self.contacts[name])
        else:
            print("Contact not found")
            
    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")
        
    @staticmethod
    def validate_phone(phone):
        if len(phone) == 10 and phone.isdigit():
            return True
        else:
            return False
    
        
p1 = Contact()



while True:
    print("\n===== PHONE BOOK =====")
    print("1. Add Contact")
    print("2. Display Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        p1.add_contact(name, phone)
        
    elif choice == "2":
        p1.display_contacts()
        
    elif choice == "3":
        name = input("Enter name to search:")
        p1.search_contact(name)
    elif choice == "4":
        p1.delete_contact
    elif choice ==  "5":
        print("Thank you for using phonebook")
        break
    else:
        print("Invalid choice")

