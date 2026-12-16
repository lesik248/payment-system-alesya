from payment_system_alesya.config import Config
from payment_system_alesya.repositories import ItemRepository


def create_item_repository(config: Config) -> ItemRepository:
    repository = ItemRepository()
    repository.load_items(config.items_path)
    return repository
