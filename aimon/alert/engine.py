"""告警引擎"""
from typing import Dict, List
from aimon.core.bus import Event

class AlertEngine:
    LEVELS = {"critical": 0, "high": 1, "medium": 2, "low": 3}

    def __init__(self, bus, config: Dict):
        self._bus = bus
        self._config = config
        self._history: List[Dict] = []
        self._channels = config.get("channels", ["log"])

    def trigger(self, level: str, message: str, source: str = "", data: Dict = None):
        alert = {
            "level": level,
            "message": message,
            "source": source,
            "data": data or {},
            "timestamp": __import__("time").time(),
        }
        self._history.append(alert)

        if "log" in self._channels:
            icons = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵"}
            print(f"{icons.get(level, '⚪')} [{level.upper()}] {message}")

        self._bus.emit(Event.ALERT_TRIGGERED, alert)

    def get_history(self, limit: int = 50) -> List[Dict]:
        return self._history[-limit:]

    def clear_history(self):
        self._history.clear()
