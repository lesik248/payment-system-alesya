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

    @property
    def item_repository(self) -> PricingStrategy:
        return self.__item_repository
    
    @property
    def provider(self) -> PaymentProvider:
        return self.__payment_provider

    @property
    def pricing_logic(self) -> PricingStrategy:
        return self.__pricing_logic
    
    @property
    def notifier(self) -> Notifier:
        return self.__notifier

