import time, threading, socket, json
from enum import Enum

class NodeRole(str, Enum):
    MASTER = "master"
    WORKER = "worker"
    STANDALONE = "standalone"

class ClusterNode:
    def __init__(self, node_id: str = None):
        self.node_id = node_id or socket.gethostname()
        self.role = NodeRole.STANDALONE
        self._running = False
        self._master_url = None

    def start(self, master_url: str = None):
        self._master_url = master_url
        self._running = True
        if master_url:
            self.role = NodeRole.WORKER
        else:
            self.role = NodeRole.STANDALONE

    def heartbeat(self) -> dict:
        return {
            "node_id": self.node_id,
            "role": self.role.value,
            "timestamp": time.time(),
        }

    def check_master(self) -> bool:
        if not self._master_url:
            return False
        try:
            import requests
            resp = requests.get(f"{self._master_url}/api/health", timeout=3)
            return resp.status_code == 200
        except:
            return False

    def promote_to_standalone(self):
        self.role = NodeRole.STANDALONE
        self._master_url = None

    def stop(self):
        self._running = False
