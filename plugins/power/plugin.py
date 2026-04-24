"""电力巡检插件"""
from plugins.base_plugin import BasePlugin

class PowerPlugin(BasePlugin):
    plugin_id = "power"
    plugin_name = "电力巡检"
    plugin_version = "1.0.0"
    plugin_description = "输电线路巡检、变电站设备监控"

    DETECTION_CLASSES = {
        "insulator":        {"id": 0, "color": "#00FF00", "label": "绝缘子", "style": "solid"},
        "broken_insulator": {"id": 1, "color": "#FF0000", "label": "破损绝缘子", "style": "bold"},
        "tower":            {"id": 2, "color": "#00BFFF", "label": "杆塔", "style": "dashed"},
        "bird_nest":        {"id": 3, "color": "#FFA500", "label": "鸟巢", "style": "bold"},
        "spark":            {"id": 4, "color": "#FF4500", "label": "放电", "style": "bold"},
    }

    DISPLAY_FIELDS = ["line_name", "tower_number", "voltage", "region", "temperature"]

    def get_rules(self) -> dict:
        return {
            "line_name":    {"required": True, "label": "线路名称"},
            "tower_number": {"required": True, "label": "杆塔编号"},
            "voltage":      {"enum": ["110kV", "220kV", "500kV"], "label": "电压等级"},
            "temperature":  {"min": -50, "max": 150, "label": "温度"},
        }

    def get_alert_rules(self) -> dict:
        return {
            "broken_insulator": {"level": "high", "action": "立即检修"},
            "spark":            {"level": "critical", "action": "紧急停电"},
            "bird_nest":        {"level": "medium", "action": "计划清除"},
            "overheat":         {"condition": "temperature > 80", "level": "high"},
        }

    def get_column_mapping(self) -> dict:
        return {
            "line_name":    ["线路名称", "线路", "line"],
            "tower_number": ["杆塔编号", "塔号", "tower"],
            "voltage":      ["电压", "电压等级", "voltage"],
            "temperature":  ["温度", "temperature"],
        }
