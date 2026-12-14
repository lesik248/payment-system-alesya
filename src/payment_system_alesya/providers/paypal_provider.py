from .payment_provider import PaymentProvider
from .models import PaymentInfo, RefundInfo
from ..mock_apis import paypal_api

ORDERS_PATH = "/v2/checkout/orders"
# TODO
CAPTURES_PATH = "/v2/payments/capture"

class PayPalProvider(PaymentProvider):
    def __init__(self, base_api_url):
        self.base_api_url = base_api_url
        self.payments: list[PaymentInfo] = []
        self.refunds: list[RefundInfo] = []
        
    
    def charge(self, user_id: str, amount_cents: int) -> PaymentInfo:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")

        create_order_args = {"user_id": user_id, "amount_cents": amount_cents}
        
        payment_id = paypal_api.post(self.base_api_url, ORDERS_PATH, create_order_args)['payment_id']
        payment_info = self.get_payment(payment_id)
        self.payments.append(payment_info)
        
        return payment_info
        
    def get_payment(self, payment_id: int) -> PaymentInfo:
        get_order_info_args = {"payment_id": payment_id}
        order_info = paypal_api.get(self.base_api_url, ORDERS_PATH, get_order_info_args)
        
        payment_info = PaymentInfo(
            payment_id=payment_id,
            user_id=order_info["payer_id"],
            amount_cents=order_info['amount'],
            currency=order_info["currency_code"],
            status=order_info["status"]
        )
        
        return payment_info
    
    def list_payments(self) -> list[PaymentInfo]:
        return self.payments
