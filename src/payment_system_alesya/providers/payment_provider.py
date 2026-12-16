from abc import ABC, abstractmethod
from .models import PaymentInfo


class PaymentProviderError(Exception):
    pass

class PaymentProvider(ABC):
    
    @staticmethod
    @abstractmethod
    def _to_payment_info(data) -> PaymentInfo:
        """Charge the user and return the provider's transaction ID."""
        
    @abstractmethod
    async def charge(self, user_id: str, amount_cents: int) -> PaymentInfo:
        """Charge the user and return the provider's transaction ID."""
        
    @abstractmethod
    async def get_payment(self, payment_id: str) -> PaymentInfo:
        """Get payment status by payment id."""
    
    @abstractmethod
    def list_payments(self) -> list[PaymentInfo]:
        """List all payments."""
