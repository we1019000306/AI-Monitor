"""依赖注入容器"""
import threading
from typing import Any, Dict

class DIContainer:
    _inst = None
    _lk = threading.Lock()

    def __new__(cls):
        with cls._lk:
            if cls._inst is None:
                cls._inst = super().__new__(cls)
                cls._inst._svc: Dict[str, Any] = {}
            return cls._inst

    def register(self, name: str, obj: Any): self._svc[name] = obj
    def get(self, name: str): return self._svc.get(name)
    def has(self, name: str): return name in self._svc
    def remove(self, name: str): self._svc.pop(name, None)
