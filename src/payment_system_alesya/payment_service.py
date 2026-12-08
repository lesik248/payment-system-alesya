from .providers.base import PaymentProvider

class PaymentService:
    def __init__(self):
        self.provider = None
        self.pricing_logic = None
    
    def set_provider(self, provider: PaymentProvider):
        self.provider = provider
    
    # pricing logic