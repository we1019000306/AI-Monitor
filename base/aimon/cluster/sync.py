import json, os, time

class SyncEngine:
    def __init__(self, repo):
        self._repo = repo
        self._cache = []
        self._last_sync = 0

    def cache(self, data: dict):
        self._cache.append({**data, "_cached_at": time.time()})

    def flush(self, master_url: str) -> int:
        if not self._cache or not master_url:
            return 0
        try:
            import requests
            resp = requests.post(f"{master_url}/api/data/batch", json=self._cache, timeout=10)
            if resp.status_code == 200:
                count = len(self._cache)
                self._cache.clear()
                self._last_sync = time.time()
                return count
        except Exception as e:
            print(f"[Sync] 同步失败: {e}")
        return 0

    def auto_sync(self, master_url: str, interval: int = 60):
        while True:
            self.flush(master_url)
            time.sleep(interval)
