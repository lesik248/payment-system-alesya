from abc import ABC, abstractmethod

class Listener(ABC):
    @abstractmethod
    def update(self, data):
        """Process notification in a specific way."""