from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch
from payment_system_alesya.mock_apis import paypal_api
from payment_system_alesya.providers.paypal_provider import PayPalProvider


class TestPayPalProvider(IsolatedAsyncioTestCase):

    async def test_charge(self):
        provider = PayPalProvider("https://example.test")

        response = {
            "id": "1",
            "payer_id": "007",
            "status": "COMPLETED",
            "amount": {"value": "1000", "currency_code": "USD"}
        }

        with patch.object(paypal_api, "post", return_value=response):
            payment = await provider.charge("007", 1000)

        self.assertEqual(payment.amount_cents, 1000)
        self.assertEqual(payment.payment_id, "1")