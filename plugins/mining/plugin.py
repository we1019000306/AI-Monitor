"""矿业安全插件"""
from plugins.base_plugin import BasePlugin

class MiningPlugin(BasePlugin):
    plugin_id = "mining"
    plugin_name = "矿业安全监控"
    plugin_version = "1.0.0"
    plugin_description = "井下人员安全、瓦斯监测、设备状态"

    DETECTION_CLASSES = {
        "miner":     {"id": 0, "color": "#00BFFF", "label": "矿工", "style": "dashed"},
        "mask":      {"id": 1, "color": "#00FF00", "label": "防尘口罩", "style": "solid"},
        "no_mask":   {"id": 2, "color": "#FF0000", "label": "未戴口罩", "style": "bold"},
        "helmet":    {"id": 3, "color": "#FFD700", "label": "矿帽", "style": "solid"},
        "no_helmet": {"id": 4, "color": "#FF4444", "label": "未戴矿帽", "style": "bold"},
    }

    DISPLAY_FIELDS = ["mine_name", "area", "gas_level", "temperature", "humidity", "workers_count"]

    def get_rules(self) -> dict:
        return {
            "gas_level":    {"min": 0, "max": 10, "label": "瓦斯浓度(%)"},
            "temperature":  {"max": 50, "label": "温度(°C)"},
            "workers_count": {"min": 0, "label": "井下人数"},
        }

    def get_alert_rules(self) -> dict:
        return {
            "no_mask":   {"level": "high", "action": "立即纠正"},
            "no_helmet": {"level": "high", "action": "立即纠正"},
            "gas_high":  {"condition": "gas_level > 1.0", "level": "critical", "action": "立即撤离"},
            "gas_warn":  {"condition": "gas_level > 0.5", "level": "medium", "action": "加强通风"},
        }

    def get_column_mapping(self) -> dict:
        return {
            "mine_name":     ["矿井名称", "煤矿", "mine"],
            "gas_level":     ["瓦斯浓度", "甲烷", "gas", "ch4"],
            "temperature":   ["温度", "temperature", "temp"],
            "workers_count": ["人数", "井下人数", "workers"],
        }
