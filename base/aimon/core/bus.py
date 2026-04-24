import threading, traceback, queue

class Event:
    SYSTEM_STARTED = "system:started"
    SYSTEM_STOPPING = "system:stopping"
    DATA_CHANGED = "data:changed"
    DETECTION_DONE = "detection:done"
    ALERT_TRIGGERED = "alert:triggered"
    FRAME_READY = "frame:ready"
    DEVICE_STATUS = "device:status"
    CLUSTER_HEARTBEAT = "cluster:heartbeat"

class EventBus:
    def __init__(self):
        self._sub = {}
        self._q = queue.Queue()
        self._worker = threading.Thread(target=self._run, daemon=True)
        self._worker.start()

    def on(self, ev, cb):
        self._sub.setdefault(ev, []).append(cb)

    def off(self, ev, cb):
        if ev in self._sub and cb in self._sub[ev]:
            self._sub[ev].remove(cb)

    def emit(self, ev, data=None, async_=True):
        if async_:
            self._q.put((ev, data))
        else:
            self._dispatch(ev, data)

    def _run(self):
        while True:
            ev, data = self._q.get()
            self._dispatch(ev, data)

    def _dispatch(self, ev, data):
        for cb in self._sub.get(ev, []):
            try:
                cb(data)
            except Exception:
                traceback.print_exc()

    def clear(self):
        self._sub.clear()
