from datetime import datetime
class Message:
    def __init__(self, sender, recipient, message,created_at):
        self.sender = sender
        self.recipient = recipient
        self.message = message
        self.created_at = str(datetime.now())

