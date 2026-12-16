import asyncio

from .listener import Listener

class Notifier:
    def __init__(self, listeners: list[Listener]):
        self.__listeners = listeners
    
    def subscribe(self, listener: Listener):
        self.__listeners.append(listener)
    
    def unsubscribe(self, listener: Listener):
        self.__listeners.remove(listener)
    
    async def notify_subscribers(self, data):
        try:
            str(data)
        except:
            raise ValueError("data must be convertable to str")
        
        await asyncio.gather(
            *(listener.update(data) for listener in self.__listeners)
        )