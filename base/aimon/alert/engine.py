import time
from aimon.core.bus import Event
from aimon.common.logger import Logger

class AlertEngine:
    LEVELS = {"critical": 0, "high": 1, "medium": 2, "low": 3}

    def __init__(self, bus, config):
        self._bus = bus
        self._config = config
        self._history = []
        self._channels = config.get("channels", ["log"])
        self._cooldown = config.get("cooldown", 300)
        self._last_alert = {}
        self._log = Logger()

    def trigger(self, level, message, source="", data=None, channels=None):
        now = time.time()
        key = f"{level}:{message}"
        if now - self._last_alert.get(key, 0) < self._cooldown:
            return
        self._last_alert[key] = now

        alert = {"level": level, "message": message, "source": source, "data": data or {}, "timestamp": now}
        self._history.append(alert)

        use_channels = channels or self._channels
        if "log" in use_channels:
            icons = {"critical": "[CRIT]", "high": "[HIGH]", "medium": "[MED]", "low": "[LOW]"}
            self._log.info(f"{icons.get(level, '')} {message}")

        self._bus.emit(Event.ALERT_TRIGGERED, alert)

    def get_history(self, limit=50):
        return self._history[-limit:]

    def clear(self):
        self._history.clear()
