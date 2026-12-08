from abc import ABC, abstractmethod
from .models import PaymentInfo, RefundInfo


class PaymentProvider(ABC):
    @abstractmethod
    def charge(self, user_id: str, amount_cents: int) -> PaymentInfo:
        """Charge the user and return the provider's transaction ID."""
    
    @abstractmethod
    def process_charge(self, payment_id: int) -> PaymentInfo:
        """Process the charge."""
        
    @abstractmethod
    def get_payment(self, payment_id: int) -> PaymentInfo:
        """Get payment status by payment id."""
    
    @abstractmethod
    def list_payments(self) -> list[PaymentInfo]:
        """List all payments."""
    
    @abstractmethod
    def refund(self, payment_id: int) -> RefundInfo:
        """Refund user's charge by payment id."""
    
    @abstractmethod
    def get_refund(self, refund_id: int) -> RefundInfo:
        """Get refund status by refund id."""
    
    @abstractmethod
    def list_refunds(self) -> list[RefundInfo]:
        """List all refunds."""
