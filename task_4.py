
# Parse user's command
 
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

# Add contact details

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

# Change contact details

def change_contact(args, contacts):
    name, phone = args
    if name not in contacts:
        return "Contact not found"
    else:
        contacts[name] = phone
        return "Contact updated."

# Show phone number

def show_phone(args, contacts):
    name = args[0]
    if name not in contacts:
        return "Contact not found"
    else:
        return contacts[name]
    
# Show all

def show_all(contacts):
    result = []
    for name, phone in contacts.items():
        result.append(f'{name} : {phone}')
    return '\n'.join(result) if result else "No contacts found!"

# Handle all command

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        command, *args = parse_input(input("Enter a command: "))

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))
        
        elif command == "all":
            print(show_all(contacts))
            
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
