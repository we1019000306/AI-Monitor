from plugins.base_plugin import BasePlugin

class PowerPlugin(BasePlugin):
    plugin_id = "power"
    plugin_name = "电力巡检"
    DETECTION_CLASSES = {
        "insulator": {"id": 0, "color": "#00FF00", "label": "绝缘子"},
        "broken": {"id": 1, "color": "#FF0000", "label": "破损"},
    }
    DISPLAY_FIELDS = ["line_name", "tower_number", "voltage"]
    def get_rules(self): return {"line_name": {"required": True}}
    def get_alert_rules(self): return {"broken": {"level": "high"}}
    def get_column_mapping(self): return {"line_name": ["线路名称"]}
