from aimon.control.base import BaseDevice

class ModbusDevice(BaseDevice):
    def __init__(self, device_id: str, host: str, port: int = 502, name: str = ""):
        super().__init__(device_id, name)
        self._host = host
        self._port = port
        self._client = None

    def connect(self) -> bool:
        try:
            from pymodbus.client import ModbusTcpClient
            self._client = ModbusTcpClient(self._host, self._port)
            self._connected = self._client.connect()
            return self._connected
        except Exception:
            return False

    def read_register(self, addr: int, count: int = 1):
        if self._connected:
            result = self._client.read_holding_registers(addr, count)
            return result.registers if hasattr(result, 'registers') else None
        return None

    def write_register(self, addr: int, value: int) -> bool:
        if self._connected:
            self._client.write_register(addr, value)
            return True
        return False

    def disconnect(self):
        if self._client:
            self._client.close()
        self._connected = False
