"""生命周期管理"""
import threading, time, json, os
from aimon.core.di import DIContainer
from aimon.core.bus import EventBus, Event
from aimon.core.plugin_manager import PluginManager
from aimon.data.adapter import DataAdapter
from aimon.data.repository import DataRepository
from aimon.alert.engine import AlertEngine
from aimon.server.app import create_app

class Lifecycle:
    def __init__(self):
        self._di = DIContainer()
        self._bus = EventBus()
        self._running = False
        self._config = self._load_config()

    def _load_config(self):
        path = "app_config.json"
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def start(self):
        self._running = True
        print("[Lifecycle] 初始化 AI-Monitor v6.0...")

        self._di.register("bus", self._bus)
        self._di.register("config", self._config)
        print("  ✓ 事件总线")

        self._adapter = DataAdapter(self._bus)
        self._di.register("adapter", self._adapter)
        self._repo = DataRepository(self._adapter)
        self._repo.load_all()
        self._di.register("repo", self._repo)
        print(f"  ✓ 数据仓库 ({len(self._repo.all())} 条)")

        self._alert = AlertEngine(self._bus, self._config.get("alert", {}))
        self._di.register("alert", self._alert)
        print("  ✓ 告警引擎")

        self._plugin_mgr = PluginManager(self._bus, self._di)
        self._plugin_mgr.discover()
        self._di.register("plugin_mgr", self._plugin_mgr)
        print(f"  ✓ 插件管理器 ({len(self._plugin_mgr.plugins)} 个)")

        app = create_app(self._di)
        self._di.register("app", app)

        def run_server():
            import uvicorn
            uvicorn.run(app, host="0.0.0.0", port=9527, log_level="warning")

        t = threading.Thread(target=run_server, daemon=True)
        t.start()
        print("  ✓ API服务器 (9527)")

        self._bus.emit(Event.SYSTEM_STARTED, {})

    def wait(self):
        while self._running:
            time.sleep(1)

    def stop(self):
        self._running = False
        self._bus.emit(Event.SYSTEM_STOPPING, {})
        if hasattr(self, "_plugin_mgr"):
            self._plugin_mgr.unload_all()
        print("[Lifecycle] 已停止")
