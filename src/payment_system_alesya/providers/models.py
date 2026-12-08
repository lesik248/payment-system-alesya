from dataclasses import dataclass
from enum import StrEnum


class PaymentStatus(StrEnum):
    REQUIRES_ACTION = "requires_action"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELED = "canceled"
    
@dataclass
class PaymentInfo:
    payment_id: int
    user_id: int
    amount_cents: int
    currency: str
    status: PaymentStatus

class RefundStatus(StrEnum):
    REQUIRES_ACTION = "requires_action"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELED = "canceled"
    
@dataclass
class RefundInfo:
    refund_id: int
    payment: PaymentInfo
    status: RefundStatus