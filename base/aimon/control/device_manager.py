class DeviceManager:
    def __init__(self):
        self._devices = {}

    def register(self, device):
        self._devices[device.device_id] = device

    def get(self, device_id):
        return self._devices.get(device_id)

    def list_all(self) -> list:
        return [{"id": d.device_id, "name": d.name, "connected": d.is_connected} for d in self._devices.values()]

    def emergency_stop_all(self):
        for d in self._devices.values():
            d.emergency_stop()

    def close(self):
        for d in self._devices.values():
            d.disconnect()
        self._devices.clear()
