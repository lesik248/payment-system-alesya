from unittest import TestCase

from payment_system_alesya.pricing.discount_feature import DiscountFeature
from payment_system_alesya.pricing.pricing_strategy import PricingStrategy
from payment_system_alesya.pricing.tax_feature import TaxFeature

class TestPricingFeatures(TestCase):

    def setUp(self):
        self.pricing = PricingStrategy()

    def test_apply_discount(self):
        discount = DiscountFeature(self.pricing, 10)

        self.assertEqual(discount.calculate(1000), 900)

    def test_full_discount(self):
        discount = DiscountFeature(self.pricing, 100)

        self.assertEqual(discount.calculate(1000), 0)
        
    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            DiscountFeature(self.pricing, 110)
    
    def test_apply_tax(self):
        tax = TaxFeature(PricingStrategy(), 20)

        result = tax.calculate(1000)

        self.assertEqual(result, 1200)