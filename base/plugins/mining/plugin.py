from plugins.base_plugin import BasePlugin

class MiningPlugin(BasePlugin):
    plugin_id = "mining"
    plugin_name = "矿业安全"
    DETECTION_CLASSES = {
        "miner": {"id": 0, "color": "#00BFFF", "label": "矿工"},
        "no_mask": {"id": 1, "color": "#FF0000", "label": "未戴口罩"},
    }
    DISPLAY_FIELDS = ["mine_name", "gas_level", "workers_count"]
    def get_rules(self): return {"gas_level": {"min": 0, "max": 10}}
    def get_alert_rules(self): return {"gas_high": {"level": "critical"}}
    def get_column_mapping(self): return {"mine_name": ["矿井名称"]}
