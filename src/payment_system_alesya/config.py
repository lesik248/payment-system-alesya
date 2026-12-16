import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    payment_provider: str
    tax_percent: int
    discount_percent: int
    paypal_base_api_url: str
    items_path: str
    notification_email: str = "lgbt@mail.ru"
    notification_message: str = "У нас купили товар!"
    log_file: str | None = None


def load_config(env_file: str = ".env") -> Config:
    load_dotenv(env_file)

    return Config(
        payment_provider=os.environ["PAYMENT_PROVIDER"],
        tax_percent=int(os.getenv("TAX_PERCENT") or 0),
        discount_percent=int(os.getenv("DISCOUNT_PERCENT") or 0),
        paypal_base_api_url=os.getenv(
            "PAYPAL_BASE_API_URL", "https://api-m.sandbox.paypal.com/"
        ),
        items_path=os.getenv("ITEMS_PATH") or
        "/Users/alesy/payment-system-alesya/data/items.json",
        notification_email=os.getenv("NOTIFICATION_EMAIL", Config.notification_email),
        notification_message=os.getenv("NOTIFICATION_MESSAGE", Config.notification_message),
        log_file=os.getenv("LOG_FILE") or None,
    )
