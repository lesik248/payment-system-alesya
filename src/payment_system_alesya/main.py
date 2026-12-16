import argparse

from payment_system_alesya.config import load_config
from payment_system_alesya.factories import create_payment_service


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("env_file", nargs="?", default=".env")
    args = parser.parse_args()
    
    config = load_config(args.env_file)
    service = create_payment_service(config)

    service.process_payment("007", "1")
