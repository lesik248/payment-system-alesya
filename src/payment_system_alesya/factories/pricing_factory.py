from payment_system_alesya.config import Config
from payment_system_alesya.pricing.discount_feature import DiscountFeature
from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from payment_system_alesya.pricing.tax_feature import TaxFeature


def create_pricing_strategy(config: Config) -> PricingStrategy:
    pricing = PricingStrategy()

    if config.discount_percent != 0:
        pricing = DiscountFeature(pricing, config.discount_percent)

    if config.tax_percent != 0:
        pricing = TaxFeature(pricing, config.tax_percent)

    return pricing
