from abc import ABC, abstractmethod

class PricingFeature(ABC):
    @abstractmethod
    def apply(self, amount_cents: int) -> int:
        """Apply this pricing feature to the current amount."""