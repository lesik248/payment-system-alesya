import json

class ItemRepository:
    items = {}
    
    def load_items(self):
        with open("./data/items.json") as fin:
            self.items = json.load(fin)
    
    def get_item(self, id: str):
        for item in self.items:
            if item['id'] == id:
                return item
        raise ValueError('item not found')