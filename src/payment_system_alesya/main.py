from payment_system_alesya.payment_service import PaymentService
from payment_system_alesya.config import Config, load_config
from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from payment_system_alesya.pricing.tax_feature import TaxFeature
from payment_system_alesya.providers.paypal_provider import PayPalProvider
from payment_system_alesya.item_repository import ItemRepository

def create_payment_service(config: Config) -> PaymentService:
    item_repository = ItemRepository()
    item_repository.load_items()

    if config.payment_provider == "paypal":
        payment_provider = PayPalProvider(
            base_api_url=config.paypal_base_api_url,
        )
    else:
        raise ValueError(
            f"Unknown payment provider: {config.payment_provider}"
        )

    pricing_logic = PricingStrategy([
        TaxFeature(tax_percent=config.tax_percent),
    ])

    return PaymentService(
        item_repository=item_repository,
        payment_provider=payment_provider,
        pricing_logic=pricing_logic,
    )


def main():
    config = load_config()
    service = create_payment_service(config)

    # Использование сервиса.