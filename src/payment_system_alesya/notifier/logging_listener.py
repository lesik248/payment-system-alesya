from .listener import Listener

class LoggingListener(Listener):
    def __init__(self, filename: str, message: str):
        self.filename = filename
        self.message = message

    def update(self, data):
        with open(self.filename, mode='w') as fin:
            fin.write(f"{self.message} {str(data)}")