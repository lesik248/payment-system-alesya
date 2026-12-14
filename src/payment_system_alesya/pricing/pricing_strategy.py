from .pricing_feature import PricingFeature

class PricingStrategy:
    def __init__(self, features: list[PricingFeature]):
        self.__features = features
    
    def calculate(self, init_price: int):
        final_price = init_price
        for feature in self.__features:
            feature.apply(final_price)
        return final_price