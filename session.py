from models.user import User


class Session:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Session, cls).__new__(cls)
        return cls._instance

    def __init__(self,session : User | None = None):
        self.session = session
        #self.session = user
    def add_session(self,user:User):
        self.session = user
    def check_session(self):
        return self.session

    def remove_session(self):
        self.session = None



