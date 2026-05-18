# empty dictionary
contacts = {}

while True:
    print('\nContact Book App')
    print('1. Create contact')
    print('2. View contact')
    print('3. Update contact')
    print('4. Delete contact')
    print('5. Search contact')
    print('6. Count contact')
    print('7. Exit')

    choice = input('Enter your choice = ')

    # Create Contact
    if choice == '1':
        name = input('Enter your name = ')

        if name in contacts:
            print(f'Contact name {name} already exists!')
        else:
            age = input('Enter age = ')
            email = input('Enter email = ')
            mobile = input('Enter mobile number = ')

            contacts[name] = {
                'age': int(age),
                'email': email,
                'mobile': mobile
            }

            print('Contact created successfully!')

    # View Contacts
    elif choice == '2':
        if not contacts:
            print('No contacts found!')
        else:
            for name, details in contacts.items():
                print(f"\nName: {name}")
                print(f"Age: {details['age']}")
                print(f"Email: {details['email']}")
                print(f"Mobile: {details['mobile']}")

    # Update Contact
    elif choice == '3':
        name = input('Enter contact name to update = ')

        if name in contacts:
            age = input('Enter new age = ')
            email = input('Enter new email = ')
            mobile = input('Enter new mobile number = ')

            contacts[name] = {
                'age': int(age),
                'email': email,
                'mobile': mobile
            }

            print('Contact updated successfully!')
        else:
            print('Contact not found!')

    # Delete Contact
    elif choice == '4':
        name = input('Enter contact name to delete = ')

        if name in contacts:
            del contacts[name]
            print('Contact deleted successfully!')
        else:
            print('Contact not found!')

    # Search Contact
    elif choice == '5':
        name = input('Enter contact name to search = ')

        if name in contacts:
            print(f"\nName: {name}")
            print(f"Age: {contacts[name]['age']}")
            print(f"Email: {contacts[name]['email']}")
            print(f"Mobile: {contacts[name]['mobile']}")
        else:
            print('Contact not found!')

    # Count Contacts
    elif choice == '6':
        print(f'Total contacts = {len(contacts)}')

    # Exit
    elif choice == '7':
        print('Exiting Contact Book App...')
        break

    else:
        print('Invalid choice!')