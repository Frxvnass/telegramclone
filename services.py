from models.user import User
from utils import hash_password, Response, check_password, load_json, save_json
from session import Session

session = Session()

CHATS_FILE = 'database/chats.json'


def register_user(username: str, full_name: str, password: str):
    users = User.load()

    if username in users:
        return Response("User already exists", 404)

    user = User(username=username, full_name=full_name, password=hash_password(password))
    users[user.username] = user.__dict__
    User.save(users)
    return Response("User successfully registered", 201)



def login_user(username: str, password: str):
    users = User.load()
    current_user = session.check_session()

    if current_user is not None:
        return Response("Already logged in", 401)

    if username not in users:
        return Response("This username not found", 404)

    user_data: dict = users[username]
    user = User.from_dict(user_data)

    if not check_password(password, user.password):
        return Response("Wrong password", 401)

    session.add_session(user)
    return Response("Logged in successfully", 200)



def logout_user():
    user = session.check_session()

    if user is None:
        return Response("Not logged in", 401)

    session.remove_session()
    return Response("Logged out successfully", 200)



def add_contact(contact_username: str):
    current_user = session.check_session()
    if current_user is None:
        return Response("You must login first", 401)

    if contact_username == current_user.username:
        return Response("You cannot add yourself", 400)

    users = User.load()

    if contact_username not in users:
        return Response("This username not found", 404)

    current_user_data = users[current_user.username]
    contacts = current_user_data.get('contacts', [])

    if contact_username in contacts:
        return Response("This contact already exists", 400)

    contacts.append(contact_username)
    current_user_data['contacts'] = contacts
    users[current_user.username] = current_user_data
    User.save(users)
    session.add_session(User.from_dict(current_user_data))
    return Response("Contact added successfully", 200)



def delete_contact(contact_username: str):
    current_user = session.check_session()
    if current_user is None:
        return Response("You must login first", 401)

    users = User.load()
    current_user_data = users[current_user.username]
    contacts = current_user_data.get('contacts', [])

    if contact_username not in contacts:
        return Response("This contact not found", 404)

    contacts.remove(contact_username)
    current_user_data['contacts'] = contacts
    users[current_user.username] = current_user_data
    User.save(users)
    session.add_session(User.from_dict(current_user_data))
    return Response("Contact deleted successfully", 200)



def list_contacts():
    current_user = session.check_session()
    if current_user is None:
        return Response("You must login first", 401)

    users = User.load()
    current_user_data = users[current_user.username]
    contacts = current_user_data.get('contacts', [])
    return Response(str({current_user.username: contacts}), 200)



def send_message(recipient_username: str, message: str):
    current_user = session.check_session()
    if current_user is None:
        return Response("You must login first", 401)

    if recipient_username == current_user.username:
        return Response("You cannot write yourself", 400)

    users = User.load()
    if recipient_username not in users:
        return Response("This username not found", 404)

    chats = load_json(CHATS_FILE)
    chat_id = f"{recipient_username}_{current_user.username}"

    if chat_id not in chats:
        chats[chat_id] = {
            recipient_username: [],
            current_user.username: []
        }

    if recipient_username not in chats[chat_id]:
        chats[chat_id][recipient_username] = []
    if current_user.username not in chats[chat_id]:
        chats[chat_id][current_user.username] = []

    chats[chat_id][current_user.username].append(message)
    save_json(CHATS_FILE, chats)
    return Response("Message sent successfully", 200)



def read_chat(recipient_username: str):
    current_user = session.check_session()
    if current_user is None:
        return Response("You must login first", 401)

    if recipient_username == current_user.username:
        return Response("You cannot write yourself", 400)

    users = User.load()
    if recipient_username not in users:
        return Response("This username not found", 404)

    chats = load_json(CHATS_FILE)
    chat_id = f"{recipient_username}_{current_user.username}"
    reverse_chat_id = f"{current_user.username}_{recipient_username}"

    if chat_id in chats:
        return Response(str({chat_id: chats[chat_id]}), 200)
    if reverse_chat_id in chats:
        return Response(str({reverse_chat_id: chats[reverse_chat_id]}), 200)

    return Response("{}", 200)
