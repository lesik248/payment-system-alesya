from .pricing_strategy import PricingStrategy

class PricingFeature(PricingStrategy):
    def __init__(self, wrapped: PricingStrategy):
        self._wrapped = wrapped
        
    def calculate(self, amount_cents: int) -> int:
        return self._wrapped.calculate(amount_cents)