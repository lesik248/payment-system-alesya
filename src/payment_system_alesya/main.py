import argparse
import asyncio
import sys
import logging
from rich.logging import RichHandler

from payment_system_alesya.config import load_config
from payment_system_alesya.factories import create_payment_service

DEMO_PAYMENTS = (
    ("007", "1"),
    ("008", "2"),
    ("009", "3"),
)


async def run():
    try:
        parser = argparse.ArgumentParser()
    except Exception as error:
        print(error)
        sys.exit(2)
        
    parser.add_argument("env_file", nargs="?", default=".env")
    args = parser.parse_args()
    
    config = load_config(args.env_file)
    service = create_payment_service(config)
    
    await asyncio.gather(
    *(
        service.process_payment(user_id, item_id)
        for user_id, item_id in DEMO_PAYMENTS
    )
)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        handlers=[
            RichHandler(rich_tracebacks=True),
        ],
    )
    try:
        asyncio.run(run())  # launch main event loop
    except Exception as error:
        print(error)
        sys.exit(1)
