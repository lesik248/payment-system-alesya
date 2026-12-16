from payment_system_alesya.config import Config
from payment_system_alesya.providers import PaymentProvider
from payment_system_alesya.providers.paypal_provider import PayPalProvider


def create_payment_provider(config: Config) -> PaymentProvider:
    if config.payment_provider == "paypal":
        return PayPalProvider(base_api_url=config.paypal_base_api_url)

    raise ValueError(f"Unknown payment provider: {config.payment_provider}")
