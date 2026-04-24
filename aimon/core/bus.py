"""事件总线"""
from enum import Enum
from typing import Any, Callable, Dict, List

class Event(str, Enum):
    SYSTEM_STARTED = "system:started"
    SYSTEM_STOPPING = "system:stopping"
    DATA_RECEIVED = "data:received"
    DATA_CHANGED = "data:changed"
    DETECTION_DONE = "detection:done"
    VIOLATION_FOUND = "violation:found"
    ALERT_TRIGGERED = "alert:triggered"
    DEVICE_CONNECTED = "device:connected"
    DEVICE_DISCONNECTED = "device:disconnected"
    ROLE_CHANGED = "role:changed"
    PLUGIN_LOADED = "plugin:loaded"
    CLUSTER_HEARTBEAT = "cluster:heartbeat"

class EventBus:
    def __init__(self):
        self._sub: Dict[str, List[Callable]] = {}

    def on(self, event: Event, cb: Callable):
        k = event.value
        if k not in self._sub: self._sub[k] = []
        self._sub[k].append(cb)

    def off(self, event: Event, cb: Callable):
        k = event.value
        if k in self._sub and cb in self._sub[k]:
            self._sub[k].remove(cb)

    def emit(self, event: Event, data: Any = None):
        for cb in self._sub.get(event.value, []):
            try: cb(data)
            except Exception as e: print(f"[Bus] {event.value} err: {e}")
