import json, os, threading
from aimon.common.logger import Logger

class DataRepository:
    def __init__(self):
        self._items = {}
        self._lk = threading.Lock()
        self._log = Logger()
        self._max = 10000

    def load_from_parser(self, items: list) -> int:
        with self._lk:
            for item in items:
                key = str(item.get("drill_code", item.get("id", len(self._items))))
                self._items[key] = item
            while len(self._items) > self._max:
                oldest = next(iter(self._items))
                del self._items[oldest]
            return len(items)

    def put(self, key, item):
        with self._lk:
            self._items[key] = item

    def get(self, key):
        return self._items.get(key)

    def all(self) -> list:
        with self._lk:
            return list(self._items.values())

    def count(self) -> int:
        return len(self._items)

    def search(self, field: str, value: str) -> list:
        return [v for v in self.all() if str(v.get(field, "")) == value]

    def clear(self):
        with self._lk:
            self._items.clear()

    def persist(self, path: str):
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.all(), f, ensure_ascii=False, indent=2)
        except Exception as e:
            self._log.err(f"持久化失败: {e}")

    def restore(self, path: str):
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.load_from_parser(data)
            except Exception as e:
                self._log.err(f"恢复失败: {e}")
