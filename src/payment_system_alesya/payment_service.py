from payment_system_alesya.providers import PaymentProvider
from payment_system_alesya.pricing import PricingStrategy
from payment_system_alesya.notifier import Notifier

class PaymentService:
    def __init__(
        self,
        item_repository,
        payment_provider: PaymentProvider,
        pricing_logic: PricingStrategy,
        notifier: Notifier,
    ):  
        self.__item_repository = item_repository
        self.__payment_provider = payment_provider
        self.__pricing_logic = pricing_logic
        self.__notifier = notifier

    def process_payment(self, user_id: str, item_id: str):
        item = self.__item_repository.get_item(item_id)
        amount_cents = self.__pricing_logic.calculate(
            item['price_cents']
        )
        payment_info = self.__payment_provider.charge(
            user_id, amount_cents)
        self.__notifier.notify_subscribers(
            payment_info
        )

