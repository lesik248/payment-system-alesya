from .listener import Listener

class EmailAlertsListener(Listener):
    def __init__(self, email: str, message: str):
        self.email = email
        self.message = message

    def update(self, data):
        print(f"Message: {self.message} {str(data)} sent to {self.email}")