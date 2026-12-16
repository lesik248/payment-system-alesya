from unittest import IsolatedAsyncioTestCase
from unittest.mock import patch

from payment_system_alesya.mock_apis import paypal_api


class PayPalAPITest(IsolatedAsyncioTestCase):
    def setUp(self):
        self.enterContext(patch.object(paypal_api, "payments", []))
        self.enterContext(patch("payment_system_alesya.mock_apis.paypal_api.asyncio.sleep"))

    async def test_create_and_get(self):
        payment = await paypal_api.post("", "", {"user_id": "007", "amount_cents": 100})
        result = await paypal_api.get("", "", {"payment_id": payment["id"]})
        self.assertEqual(result, payment)
        self.assertEqual(result["amount"]["value"], "100")

    async def test_invalid_payments_are_not_saved(self):
        for args in [
            {},
            {"user_id": "  ", "amount_cents": 100},
            {"user_id": "007", "amount_cents": "100"},
            {"user_id": "007", "amount_cents": True},
            {"user_id": "007", "amount_cents": 0},
            {"user_id": "007", "amount_cents": -1},
        ]:
            with self.subTest(args=args):
                with self.assertRaises(paypal_api.APIError) as error:
                    await paypal_api.post("", "", args)
                self.assertEqual(error.exception.status_code, 422)
        self.assertEqual(paypal_api.payments, [])

    async def test_invalid_and_unknown_payment_ids(self):
        for args, status in [({}, 422), ({"payment_id": " "}, 422), ({"payment_id": "unknown"}, 404)]:
            with self.subTest(args=args):
                with self.assertRaises(paypal_api.APIError) as error:
                    await paypal_api.get("", "", args)
                self.assertEqual(error.exception.status_code, status)
