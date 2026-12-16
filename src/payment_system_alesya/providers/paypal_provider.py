from collections.abc import Awaitable

from ..mock_apis import paypal_api
from .models import PaymentInfo, PaymentStatus
from .payment_provider import PaymentProvider, PaymentProviderError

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

    async def _request_payment(self, request: Awaitable[dict]) -> PaymentInfo:
        try:
            data = await request
        except paypal_api.APIError as error:
            raise PaymentProviderError(error) from error

        try:
            return self._to_payment_info(data)
        except Exception as error:
            raise PaymentProviderError(
                f"Can't translate PayPal data to PaymentInfo: {error}"
            ) from error

    async def charge(self, user_id: str, amount_cents: int) -> PaymentInfo:
        args = {"user_id": user_id, "amount_cents": amount_cents}
        payment_info = await self._request_payment(
            paypal_api.post(self.base_api_url, ORDERS_PATH, args)
        )
        self.__payments.append(payment_info)
        return payment_info

    async def get_payment(self, payment_id: str) -> PaymentInfo:
        args = {"payment_id": payment_id}
        return await self._request_payment(
            paypal_api.get(self.base_api_url, ORDERS_PATH, args)
        )

    def list_payments(self) -> list[PaymentInfo]:
        return self.__payments.copy()
