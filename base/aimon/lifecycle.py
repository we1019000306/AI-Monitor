import threading, time, json, os
from aimon.core.di import DIContainer
from aimon.core.bus import EventBus, Event
from aimon.data.repository import DataRepository
from aimon.alert.engine import AlertEngine
from aimon.server.app import create_app

class Lifecycle:
    def __init__(self, project_dir: str, project_name: str):
        self._di = DIContainer()
        self._bus = EventBus()
        self._running = False
        self._project_dir = project_dir
        self._project_name = project_name

    def start(self):
        self._running = True
        print("[启动] AI-Monitor 初始化...")

        self._di.register("bus", self._bus)
        self._di.register("repo", DataRepository())
        self._di.register("alert", AlertEngine(self._bus, {"channels": ["log"]}))

        config = self._load_project_config()
        self._di.register("project_config", config)

        app = create_app(self._di)
        port = self._load_app_config().get("server", {}).get("port", 9527)

        def run():
            import uvicorn
            uvicorn.run(app, host="0.0.0.0", port=port, log_level="warning")
        threading.Thread(target=run, daemon=True).start()

        self._bus.emit(Event.SYSTEM_STARTED)

    def _load_project_config(self):
        path = os.path.join(self._project_dir, "config.json")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _load_app_config(self):
        path = "app_config.json"
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def wait(self):
        while self._running:
            time.sleep(1)

    def stop(self):
        self._running = False
        self._bus.emit(Event.SYSTEM_STOPPING)
        self._bus.clear()
        self._di.clear()
        print("[停止] 已关闭")
