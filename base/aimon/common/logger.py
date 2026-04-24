import logging, os
from datetime import datetime

class Logger:
    _inst = None

    def __new__(cls):
        if cls._inst is None:
            cls._inst = super().__new__(cls)
            os.makedirs("logs", exist_ok=True)
            cls._inst._log = logging.getLogger("AI-Monitor")
            cls._inst._log.setLevel(logging.INFO)
            h = logging.StreamHandler()
            h.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)s %(message)s", "%H:%M:%S"))
            cls._inst._log.addHandler(h)
        return cls._inst

    def info(self, m): self._log.info(m)
    def warn(self, m): self._log.warning(m)
    def err(self, m): self._log.error(m)
