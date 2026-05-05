import json
from json import JSONDecodeError

from models.language import Language
from datetime import datetime
from utils import generate_id

class User:
    def __init__(self,
                 username:str,
                 full_name,
                 password,
                 contacts :list |None = None,
                 language:Language | None = None,
                 created_at:datetime | None = None,
                 ):
        self.id = generate_id()
        self.username = username
        self.password = password
        self.full_name = full_name
        self.language = language or Language.English.value
        self.created_at = created_at or str(datetime.now())
        self.contacts = contacts or []
    @staticmethod
    def save(users: dict[str, dict[str, str]]):
        with open('database/users.json', 'w') as f:
            json.dump(users, f,indent = 2)
            print("Uer saved")

    def add_contact(self):
        pass

    @staticmethod
    def load():
        try:
            with open('database/users.json', 'r') as f:
                return json.load(f)
        except JSONDecodeError as e:
            return {}


    @staticmethod
    def from_dict(user_data : dict):
        return User(
            username = user_data.get('username'),
            password = user_data.get("password"),
            full_name = user_data.get("full_name"),
            language = user_data.get("language"),
            created_at = user_data.get('created_at'),
            contacts = user_data.get('contacts'),
        )

