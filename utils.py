from uuid import uuid4
import bcrypt
import json
from json import JSONDecodeError


def generate_id():
    return str(uuid4())



def hash_password(password: str):
    encoded_password = password.encode('utf-8')
    return bcrypt.hashpw(encoded_password, bcrypt.gensalt(8)).decode('utf-8')



def check_password(password: str, hashed_password: str):
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))



def load_json(file_path: str):
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            if isinstance(data, dict):
                return data
            return {}
    except (FileNotFoundError, JSONDecodeError):
        return {}



def save_json(file_path: str, data: dict):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)


class Response:
    def __init__(self, message: str, statuscode: int = 200):
        self.statuscode = statuscode
        self.message = message

    def __str__(self):
        return f"Message: {self.message}\nStatus Code: {self.statuscode}"
