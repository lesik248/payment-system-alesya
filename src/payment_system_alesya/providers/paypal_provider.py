from .payment_provider import PaymentProvider
from .models import PaymentInfo, PaymentStatus
from ..mock_apis import paypal_api

ORDERS_PATH = "/v2/checkout/orders"

class PayPalProvider(PaymentProvider):
    def __init__(self, base_api_url):
        self.base_api_url = base_api_url
        self.__payments: list[PaymentInfo] = []    
        
    @staticmethod
    def _to_payment_info(data: dict) -> PaymentInfo:
        status_map = {
            "COMPLETED": PaymentStatus.SUCCEEDED,
        }

        return PaymentInfo(
            payment_id=data["id"],
            user_id=data["payer_id"],
            amount_cents=int(data["amount"]["value"]),
            currency=data["amount"]["currency_code"],
            status=status_map[data["status"]],
        )
    
    def charge(self, user_id: str, amount_cents: int) -> PaymentInfo:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")

        create_order_args = {"user_id": user_id, "amount_cents": amount_cents}
        
        payment_dict = paypal_api.post(self.base_api_url, ORDERS_PATH, create_order_args)
        payment_info = self._to_payment_info(payment_dict)
        self.__payments.append(payment_info)
        
        return payment_info 
        
    def get_payment(self, payment_id: str) -> PaymentInfo:
        get_order_info_args = {"payment_id": payment_id}
        payment_dict = paypal_api.get(self.base_api_url, ORDERS_PATH, get_order_info_args)
        
        payment_info = self._to_payment_info(payment_dict)

        return payment_info
    
    def list_payments(self) -> list[PaymentInfo]:
        return self.__payments.copy()
