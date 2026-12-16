import asyncio
from uuid import uuid4

from pydantic import ValidationError

from .paypal_schemas import CreatePaymentRequest, GetPaymentRequest


class APIError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"{status_code}: {message}")


payments: list[dict] = []


async def get(base_url: str, endpoint_str: str, args: dict) -> dict:
    await asyncio.sleep(1)

    try:
        request = GetPaymentRequest.model_validate(args)
    except ValidationError as error:
        raise APIError(422, str(error)) from error

    for payment in payments:
        if payment["id"] == request.payment_id:
            return payment
    raise APIError(404, "Payment Not Found")


async def post(base_url: str, endpoint_str: str, args: dict) -> dict:
    await asyncio.sleep(1)

    try:
        request = CreatePaymentRequest.model_validate(args)
    except ValidationError as error:
        raise APIError(422, str(error)) from error

    payment = {
        "id": str(uuid4()),
        "status": "COMPLETED",
        "payer_id": request.user_id,
        "amount": {
            "currency_code": "USD",
            "value": str(request.amount_cents),
        },
    }
    payments.append(payment)
    return payment
