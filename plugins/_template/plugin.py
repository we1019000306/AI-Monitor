"""行业插件模板 - 复制此文件夹创建新行业"""
from plugins.base_plugin import BasePlugin

class TemplatePlugin(BasePlugin):
    plugin_id = "template"
    plugin_name = "模板插件"
    plugin_version = "1.0.0"
    plugin_description = "复制此模板创建新行业插件"

    DETECTION_CLASSES = {
        "object_normal": {"id": 0, "color": "#00FF00", "label": "正常", "style": "solid"},
        "object_defect": {"id": 1, "color": "#FF0000", "label": "缺陷", "style": "bold"},
    }

    DISPLAY_FIELDS = ["name", "status", "location"]

    def get_rules(self) -> dict:
        return {"name": {"required": True}}

    def get_alert_rules(self) -> dict:
        return {"object_defect": {"level": "high", "action": "检查"}}

    def get_column_mapping(self) -> dict:
        return {"name": ["名称", "name"], "status": ["状态", "status"]}
