from .listener import Listener

class LoggingListener(Listener):
    def __init__(self, filename: str, message: str):
        self.filename = filename
        self.message = message

    async def update(self, data):
        with open(self.filename, mode="a", encoding="utf-8") as log:
            log.write(f"{self.message} {data}\n")
