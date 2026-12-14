from .pricing_feature import PricingFeature


class TaxFeature(PricingFeature):
    def __init__(self, tax_percent: int):
        if tax_percent <= 0:
            raise ValueError("tax_percent must be greater than 0")

        self.__tax_percent = tax_percent
    
    def apply(self, amount_cents: int) -> int:
        tax_cents = round(amount_cents * self.__tax_percent / 100)
        return amount_cents + tax_cents