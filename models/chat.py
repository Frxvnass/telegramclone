
from message import *
class Chat:
    def __init__(self,users,chat_id,message):
        self.users = users
        self.message = [] or message
        self.chat_id = chat_id
        self.created_at = str(datetime.now())

    def __str__(self):
        return f""



