from .pricing_feature import PricingFeature


class TaxFeature(PricingFeature):
    def __init__(self, tax_percent: int):
        if tax_percent <= 0:
            raise ValueError("tax_percent must be greater than 0")

        self.__tax_percent = tax_percent