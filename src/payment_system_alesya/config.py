import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    payment_provider: str
    tax_percent: int
    discount_percent: int
    paypal_base_api_url: str
    

def load_config() -> Config:
    load_dotenv()

    return Config(
        payment_provider=os.environ["PAYMENT_PROVIDER"],
        tax_percent=int(os.getenv("TAX_PERCENT", "20")),
        discount_percent=int(os.getenv("DISCOUNT_PERCENT", "5")),
        paypal_base_api_url=str(os.getenv("PAYPAL_BASE_API_URL", "https://api-m.sandbox.paypal.com/"))
    )