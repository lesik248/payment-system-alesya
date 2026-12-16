from payment_system_alesya.config import Config, load_config
from payment_system_alesya.item_repository import ItemRepository
from payment_system_alesya.notifier import EmailAlertsListener, LoggingListener, Notifier
from payment_system_alesya.payment_service import PaymentService
from payment_system_alesya.pricing.discount_feature import DiscountFeature
from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from payment_system_alesya.pricing.tax_feature import TaxFeature
from payment_system_alesya.providers import PaymentProvider
from payment_system_alesya.providers.paypal_provider import PayPalProvider


def create_item_repository(config: Config) -> ItemRepository:
    repository = ItemRepository()
    repository.load_items(config.items_path)
    return repository


def create_payment_provider(config: Config) -> PaymentProvider:
    if config.payment_provider == "paypal":
        return PayPalProvider(base_api_url=config.paypal_base_api_url)

    raise ValueError(f"Unknown payment provider: {config.payment_provider}")


def create_pricing_strategy(config: Config) -> PricingStrategy:
    pricing = PricingStrategy()

    if config.discount_percent != 0:
        pricing = DiscountFeature(pricing, config.discount_percent)

    if config.tax_percent != 0:
        pricing = TaxFeature(pricing, config.tax_percent)

    return pricing


def create_notifier(config: Config) -> Notifier:
    notifier = Notifier(listeners=[])

    if config.notification_email:
        notifier.subscribe(
            EmailAlertsListener(
                email=config.notification_email, message=config.notification_message
            )
        )

    if config.log_file:
        notifier.subscribe(
            LoggingListener(filename=config.log_file, message=config.notification_message)
        )

    return notifier


def create_payment_service(config: Config) -> PaymentService:
    return PaymentService(
        item_repository=create_item_repository(config),
        payment_provider=create_payment_provider(config),
        pricing_logic=create_pricing_strategy(config),
        notifier=create_notifier(config),
    )


def main():
    config = load_config()
    service = create_payment_service(config)

    service.process_payment("007", "1")
