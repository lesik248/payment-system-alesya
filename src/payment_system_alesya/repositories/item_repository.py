import json
from pydantic import BaseModel, ConfigDict, Field, TypeAdapter
from pathlib import Path

class Item(BaseModel):
    model_config = ConfigDict(
        strict=True,
        str_strip_whitespace=True,
    )

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    price_cents: int = Field(ge=0)


class ItemRepository:
    def __init__(self):
        self.items: list[Item] = []
    
    def load_items(self, items_path: str):
        path = Path(items_path)
        with path.open(encoding="utf-8") as fin:
            items = json.load(fin)
            
        self.items = TypeAdapter(list[Item]).validate_python(items)
    
    def get_item(self, id: str):
        for item in self.items:
            if item.id == id:
                return item
        raise ValueError('Item not found')
