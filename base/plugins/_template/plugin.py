from plugins.base_plugin import BasePlugin

class TemplatePlugin(BasePlugin):
    plugin_id = "template"
    plugin_name = "模板"

    DETECTION_CLASSES = {
        "object": {"id": 0, "color": "#00FF00", "label": "目标"},
    }
    DISPLAY_FIELDS = ["name", "status"]

    def get_rules(self): return {"name": {"required": True}}
    def get_alert_rules(self): return {}
    def get_column_mapping(self): return {"name": ["名称", "name"]}
