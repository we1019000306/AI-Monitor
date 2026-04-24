"""钻井行业插件"""
from plugins.base_plugin import BasePlugin

class DrillPlugin(BasePlugin):
    plugin_id = "drill"
    plugin_name = "钻井智能监控"
    plugin_version = "1.0.0"
    plugin_description = "钻井现场安全装备检测、数据监控、风险告警"

    DETECTION_CLASSES = {
        "person":     {"id": 0, "color": "#00BFFF", "label": "人员", "style": "dashed"},
        "helmet":     {"id": 1, "color": "#FFD700", "label": "安全帽", "style": "solid"},
        "no_helmet":  {"id": 2, "color": "#FF4444", "label": "未戴安全帽", "style": "bold"},
        "uniform":    {"id": 3, "color": "#00FF00", "label": "工作服", "style": "solid"},
        "no_uniform": {"id": 4, "color": "#FF4444", "label": "未穿工作服", "style": "bold"},
    }

    DISPLAY_FIELDS = ["drill_code", "hole_number", "current_depth", "daily_footage",
                       "aperture", "pressure", "rpm", "flow", "branch"]

    def get_rules(self) -> dict:
        return {
            "drill_code":    {"required": True, "pattern": r"^\d+", "label": "钻井编号"},
            "current_depth": {"min": 0, "max": 10000, "label": "当前井深"},
            "daily_footage": {"min": 0, "max": 500, "label": "日进尺"},
            "pressure":      {"label": "钻压"},
            "rpm":           {"label": "转速"},
        }

    def get_alert_rules(self) -> dict:
        return {
            "no_helmet":  {"level": "high", "score": 50, "action": "立即整改"},
            "no_uniform": {"level": "medium", "score": 30, "action": "提醒更换"},
            "depth_anomaly": {"condition": "current_depth < 0", "level": "high"},
            "footage_high":  {"condition": "daily_footage > 200", "level": "medium"},
        }

    def get_column_mapping(self) -> dict:
        return {
            "drill_code":    ["钻井编号", "钻机编号", "drill_code", "code"],
            "hole_number":   ["孔号", "井号", "hole_number"],
            "current_depth": ["钻孔深度", "井深", "深度", "depth"],
            "daily_footage": ["日进尺", "进尺", "footage"],
            "pressure":      ["钻压", "pressure"],
            "rpm":           ["转速", "rpm"],
            "flow":          ["排量", "flow"],
            "branch":        ["分公司", "branch"],
            "location":      ["施工地点", "地点", "location"],
            "project_name":  ["项目名称", "工程名称", "project_name"],
        }
