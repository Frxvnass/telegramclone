from utils import Response
from services import (
    login_user,
    register_user,
    logout_user,
    add_contact,
    delete_contact,
    list_contacts,
    send_message,
    read_chat,
)


def menu():
    print("""
         Login          => 1
         Register       => 2
         Logout         => 3
         Add contact    => 4
         Delete contact => 5
         Contacts list  => 6
         Send message   => 7
         Read chat      => 8
         Exit           => q
    """)
    return input("Enter your choice: ")



def run():
    while True:
        choice = menu()

        if choice == '1':
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            response: Response = login_user(username, password)
            print(response)

        elif choice == '2':
            username = input("Enter your username: ")
            full_name = input("Enter your full name: ")
            password = input("Enter your password: ")
            response: Response = register_user(username, full_name, password)
            print(response)

        elif choice == '3':
            response: Response = logout_user()
            print(response)

        elif choice == '4':
            contact_username = input("Enter contact username: ")
            response: Response = add_contact(contact_username)
            print(response)

        elif choice == '5':
            contact_username = input("Enter contact username: ")
            response: Response = delete_contact(contact_username)
            print(response)

        elif choice == '6':
            response: Response = list_contacts()
            print(response)

        elif choice == '7':
            recipient_username = input("Enter recipient username: ")
            message = input("Enter message: ")
            response: Response = send_message(recipient_username, message)
            print(response)

        elif choice == '8':
            recipient_username = input("Enter recipient username: ")
            response: Response = read_chat(recipient_username)
            print(response)

        elif choice == 'q':
            break

        else:
            print("Wrong choice")


if __name__ == "__main__":
    run()
