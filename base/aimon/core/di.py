import threading

class DIContainer:
    _inst = None
    _lk = threading.Lock()

    def __new__(cls):
        with cls._lk:
            if cls._inst is None:
                cls._inst = super().__new__(cls)
                cls._inst._svc = {}
            return cls._inst

    def register(self, k, v):
        self._svc[k] = v

    def get(self, k):
        return self._svc.get(k)

    def has(self, k):
        return k in self._svc

    def remove(self, k):
        self._svc.pop(k, None)

    def clear(self):
        self._svc.clear()
