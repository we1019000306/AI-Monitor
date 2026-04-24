class BaseDevice:
    def __init__(self, device_id: str, name: str = ""):
        self.device_id = device_id
        self.name = name
        self._connected = False

    def connect(self) -> bool: return False
    def disconnect(self): pass
    def read(self, param: str): return None
    def write(self, param: str, value) -> bool: return False
    def emergency_stop(self) -> bool: return False

    @property
    def is_connected(self) -> bool: return self._connected
