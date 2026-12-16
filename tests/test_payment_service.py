from unittest import TestCase
from unittest.mock import patch

from payment_system_alesya.config import Config
from payment_system_alesya.factories import create_payment_service
from payment_system_alesya.mock_apis import paypal_api


class PaymentServiceTest(TestCase):
    def test_payment_with_default_catalog(self):
        config = Config(
            payment_provider="paypal",
            tax_percent=20,
            discount_percent=5,
            paypal_base_api_url="https://example.test",
            notification_email="",
        )
        service = create_payment_service(config)

        with patch.object(paypal_api, "payments", []) as payments:
            service.process_payment("007", "1")
            self.assertEqual(len(payments), 1)
            self.assertEqual(payments[0]["amount"]["value"], "1254")
