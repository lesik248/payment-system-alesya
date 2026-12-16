from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from .pricing_feature import PricingFeature

class TaxFeature(PricingFeature):
    def __init__(self, wrapped: PricingStrategy, tax_percent: int):
        if tax_percent <= 0:
            raise ValueError("tax_percent must be greater than 0")

        super().__init__(wrapped)        
        self.__tax_percent = tax_percent  
    
    def calculate(self, amount_cents: int) -> int:
        amount = super().calculate(amount_cents)
        tax = round(amount * self.__tax_percent / 100)
        return amount + tax