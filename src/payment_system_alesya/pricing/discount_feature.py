from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from .pricing_feature import PricingFeature

class DiscountFeature(PricingFeature):
    def __init__(self, wrapped: PricingStrategy, discount_percent: int):
        if discount_percent <= 0 or discount_percent > 100:
            raise ValueError("discount_percent must be between 0 and 100")

        super().__init__(wrapped)
        self.__discount_percent = discount_percent

    def calculate(self, amount_cents: int) -> int:
        amount = super().calculate(amount_cents)
        discount = round(amount * self.__discount_percent / 100)
        return amount - discount