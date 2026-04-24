class BasePlugin:
    plugin_id = ""
    plugin_name = ""
    DETECTION_CLASSES = {}
    DISPLAY_FIELDS = []

    def on_load(self, bus, di): self.bus, self.di = bus, di
    def on_unload(self): pass
    def get_rules(self) -> dict: return {}
    def get_alert_rules(self) -> dict: return {}
    def get_column_mapping(self) -> dict: return {}
