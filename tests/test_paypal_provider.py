from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

from payment_system_alesya.mock_apis import paypal_api
from payment_system_alesya.providers import PaymentProviderError
from payment_system_alesya.providers.paypal_provider import PayPalProvider


class PayPalProviderTest(IsolatedAsyncioTestCase):
    def setUp(self):
        self.provider = PayPalProvider("https://example.test")

    async def test_get_preserves_api_error(self):
        cause = paypal_api.APIError(404, "Payment Not Found")
        with patch.object(paypal_api, "get", side_effect=cause):
            with self.assertRaises(PaymentProviderError) as caught:
                await self.provider.get_payment("missing")
        self.assertEqual(caught.exception.status_code, 404)
        self.assertIs(caught.exception.__cause__, cause)

    async def test_invalid_charge_response_is_not_saved(self):
        for amount, cause in [({}, KeyError), (None, TypeError), ({"value": "abc"}, ValueError)]:
            data = {"id": "1", "payer_id": "007", "amount": amount}
            with self.subTest(amount=amount), patch.object(paypal_api, "post", return_value=data):
                with self.assertRaises(PaymentProviderError) as caught:
                    await self.provider.charge("007", 100)
                self.assertIsNone(caught.exception.status_code)
                self.assertIsInstance(caught.exception.__cause__, cause)
        self.assertEqual(self.provider.list_payments(), [])
