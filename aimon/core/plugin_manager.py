"""插件管理器"""
import os
import importlib.util
from typing import Dict

class PluginManager:
    def __init__(self, bus, di):
        self._bus = bus
        self._di = di
        self._plugins: Dict = {}
        self._active = None

    @property
    def plugins(self) -> Dict: return self._plugins
    @property
    def active(self): return self._active

    def discover(self):
        path = os.path.join(os.getcwd(), "plugins")
        if not os.path.exists(path): return
        for name in os.listdir(path):
            if name.startswith("_"): continue
            pdir = os.path.join(path, name)
            pfile = os.path.join(pdir, "plugin.py")
            if os.path.isdir(pdir) and os.path.exists(pfile):
                self._load_plugin(name, pfile)

    def _load_plugin(self, name: str, filepath: str):
        try:
            spec = importlib.util.spec_from_file_location(f"plugins.{name}", filepath)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            for attr in dir(mod):
                obj = getattr(mod, attr)
                if isinstance(obj, type) and hasattr(obj, "plugin_id") and attr.endswith("Plugin"):
                    plugin = obj()
                    plugin.on_load(self._bus, self._di)
                    self._plugins[plugin.plugin_id] = plugin
                    if not self._active:
                        self._active = plugin
                    print(f"[PluginMgr] 已加载: {plugin.plugin_id} - {plugin.plugin_name}")
                    break
        except Exception as e:
            print(f"[PluginMgr] 加载失败 [{name}]: {e}")

    def unload_all(self):
        for p in self._plugins.values():
            try: p.on_unload()
            except: pass
        self._plugins.clear()
