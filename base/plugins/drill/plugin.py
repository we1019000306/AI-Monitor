from plugins.base_plugin import BasePlugin

class DrillPlugin(BasePlugin):
    plugin_id = "drill"
    plugin_name = "钻井监控"

    DETECTION_CLASSES = {
        "person":     {"id": 0, "color": "#00BFFF", "label": "人员"},
        "helmet":     {"id": 1, "color": "#FFD700", "label": "安全帽"},
        "no_helmet":  {"id": 2, "color": "#FF4444", "label": "未戴安全帽"},
        "uniform":    {"id": 3, "color": "#00FF00", "label": "工作服"},
        "no_uniform": {"id": 4, "color": "#FF4444", "label": "未穿工作服"},
    }
    DISPLAY_FIELDS = ["drill_code", "hole_number", "current_depth", "daily_footage", "pressure", "rpm", "flow", "branch"]

    def get_rules(self): return {
        "drill_code": {"required": True, "label": "钻井编号"},
        "current_depth": {"min": 0, "max": 10000, "label": "井深"},
    }
    def get_alert_rules(self): return {
        "no_helmet": {"level": "high", "action": "立即整改"},
        "no_uniform": {"level": "medium", "action": "提醒更换"},
    }
    def get_column_mapping(self): return {
        "drill_code": ["钻井编号", "钻机编号", "code"],
        "hole_number": ["孔号", "井号"],
        "current_depth": ["钻孔深度", "井深", "深度"],
        "daily_footage": ["日进尺", "进尺"],
        "pressure": ["钻压"],
        "rpm": ["转速"],
        "flow": ["排量"],
        "branch": ["分公司"],
        "project_name": ["项目名称"],
    }
