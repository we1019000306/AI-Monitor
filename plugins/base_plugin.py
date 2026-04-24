"""行业插件基类"""
from abc import ABC, abstractmethod

class BasePlugin(ABC):
    plugin_id: str = ""
    plugin_name: str = ""
    plugin_version: str = ""
    plugin_description: str = ""
    DETECTION_CLASSES: dict = {}
    DISPLAY_FIELDS: list = []

    def on_load(self, bus, di):
        self.bus = bus
        self.di = di
        print(f"[Plugin] {self.plugin_id} 已加载")

    def on_unload(self):
        print(f"[Plugin] {self.plugin_id} 已卸载")

    @abstractmethod
    def get_rules(self) -> dict: pass

    @abstractmethod
    def get_alert_rules(self) -> dict: pass

    @abstractmethod
    def get_column_mapping(self) -> dict: pass
