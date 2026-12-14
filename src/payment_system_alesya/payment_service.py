from payment_system_alesya.providers import PaymentProvider
from payment_system_alesya.pricing import PricingStrategy

class PaymentService:
    def __init__(
        self,
        provider: PaymentProvider,
        pricing_logic: PricingStrategy,
    ):
        self.__provider = provider
        self.__pricing_logic = pricing_logic

    @property
    def provider(self) -> PaymentProvider:
        return self.__provider

    @property
    def pricing_logic(self) -> PricingStrategy:
        return self.__pricing_logic

