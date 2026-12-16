from abc import ABC, abstractmethod

class Listener(ABC):
    @abstractmethod
    async def update(self, data):
        """Process notification in a specific way."""