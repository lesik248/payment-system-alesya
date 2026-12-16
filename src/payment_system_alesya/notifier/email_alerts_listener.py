import asyncio

from .listener import Listener

class EmailAlertsListener(Listener):
    def __init__(self, email: str, message: str):
        self.email = email
        self.message = message

    async def update(self, data):
        await asyncio.sleep(1)
        print(f"Message: {self.message} {str(data)} sent to {self.email}")