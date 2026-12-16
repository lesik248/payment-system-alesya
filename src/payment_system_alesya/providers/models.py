from dataclasses import dataclass
from enum import StrEnum

class PaymentStatus(StrEnum):
    REQUIRES_ACTION = "requires_action"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELED = "canceled"
    
@dataclass
class PaymentInfo:
    payment_id: str
    user_id: str
    amount_cents: int
    currency: str
    status: PaymentStatus