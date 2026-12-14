from .pricing_feature import PricingFeature

class DiscountFeature(PricingFeature):
    def __init__(self, discount_percent: int):
        if discount_percent <= 0 or discount_percent > 100:
            raise ValueError("discount_percent must be between 0 and 100")

        self.__discount_percent = discount_percent
    
    def apply(self, amount_cents: int) -> int:
        discount_cents = round(amount_cents * self.__discount_percent / 100)
        return amount_cents - discount_cents