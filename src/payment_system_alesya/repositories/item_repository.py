import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Item:
    name: str
    init_price: int


class ItemRepository:
    items = {}
    
    def load_items(self, items_path: str | None = None):
        if items_path:
            path = Path(items_path)
        else:
            path = Path(__file__).resolve().parents[3] / "data" / "items.json"
        try:
            with path.open(encoding="utf-8") as fin:
                self.items = json.load(fin)
        except FileNotFoundError as error:
            raise FileNotFoundError(f"no file at path {path}") from error
    
    def get_item(self, id: str):
        for item in self.items:
            if item['id'] == id:
                return item
        raise ValueError('item not found')
