from payment_system_alesya.config import Config
from payment_system_alesya.services import PaymentService

from .item_repository_factory import create_item_repository
from .notifier_factory import create_notifier
from .payment_provider_factory import create_payment_provider
from .pricing_factory import create_pricing_strategy


def create_payment_service(config: Config) -> PaymentService:
    try:
        return PaymentService(
            item_repository=create_item_repository(config),
            payment_provider=create_payment_provider(config),
            pricing_logic=create_pricing_strategy(config),
            notifier=create_notifier(config),
        )
    except Exception as error:
        raise Exception(f"Error at service factory: {error}")