from payment_system_alesya.providers import PaymentProvider
from payment_system_alesya.pricing import PricingStrategy
from payment_system_alesya.notifier import Notifier
from payment_system_alesya.providers.payment_provider import PaymentProviderError
from payment_system_alesya.repositories.item_repository import ItemRepository

class PaymentServiceError(Exception):
    pass

class PaymentService:
    def __init__(
        self,
        item_repository: ItemRepository,
        payment_provider: PaymentProvider,
        pricing_logic: PricingStrategy,
        notifier: Notifier,
    ):  
        self.__item_repository = item_repository
        self.__payment_provider = payment_provider
        self.__pricing_logic = pricing_logic
        self.__notifier = notifier

    async def process_payment(self, user_id: str, item_id: str):
        try:
            item = self.__item_repository.get_item(item_id)
        except Exception as error:
            raise PaymentServiceError(f"Item repo access error: {error}") from error
        
        amount_cents = self.__pricing_logic.calculate(
            item.price_cents
        )
        try:
            payment_info = await self.__payment_provider.charge(
                user_id, amount_cents
            )
        except PaymentProviderError as error:
            raise PaymentServiceError(f"Payment processing failed: {error}") from error
        
        await self.__notifier.notify_subscribers(
            payment_info
        )

