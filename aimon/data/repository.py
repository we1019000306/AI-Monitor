"""统一数据仓库"""
from typing import List, Dict, Optional

class DataRepository:
    def __init__(self, adapter):
        self._adapter = adapter
        self._items: Dict[str, Dict] = {}
        self._sources = []

    def add_source(self, path: str, id_field: str = "id") -> int:
        self._sources.append({"path": path, "id_field": id_field})
        data = self._adapter.load(path)
        for item in data:
            item["_source"] = path
            key = str(item.get(id_field, len(self._items)))
            self._items[key] = item
        return len(data)

    def load_all(self):
        config_path = "app_config.json"
        import json, os
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                config = json.loads(f.read())
            for src_type, src_config in config.get("data", {}).items():
                if isinstance(src_config, dict) and src_config.get("enabled"):
                    path = src_config.get("path", "")
                    if path and os.path.exists(path):
                        self.add_source(path)

    def all(self) -> List[Dict]: return list(self._items.values())
    def get(self, key: str) -> Optional[Dict]: return self._items.get(key)
    def put(self, key: str, item: Dict): self._items[key] = item
    def delete(self, key: str): self._items.pop(key, None)
    def count(self) -> int: return len(self._items)
    def search(self, field: str, value: str) -> List[Dict]:
        return [v for v in self._items.values() if str(v.get(field, "")) == value]
    def clear(self): self._items.clear()
