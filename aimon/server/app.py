"""FastAPI 应用"""
from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
import json, time, os

def create_app(di):
    app = FastAPI(title="AI-Monitor v6.0", version="6.0.0")

    @app.get("/")
    async def index():
        web_path = os.path.join(os.getcwd(), "web", "index.html")
        if os.path.exists(web_path):
            return FileResponse(web_path)
        return {"message": "AI-Monitor v6.0 API", "docs": "/docs"}

    @app.get("/api/status")
    async def status(mode: str = "user"):
        repo = di.get("repo")
        plugin_mgr = di.get("plugin_mgr")
        active = plugin_mgr.active if plugin_mgr else None
        return {
            "version": "6.0.0",
            "status": "running",
            "mode": mode,
            "data_count": repo.count() if repo else 0,
            "active_plugin": active.plugin_id if active else "drill",
            "active_plugin_name": active.plugin_name if active else "钻井监控",
            "plugins": list(plugin_mgr.plugins.keys()) if plugin_mgr and mode == "admin" else [],
        }

    @app.get("/api/projects")
    async def projects():
        repo = di.get("repo")
        items = repo.all() if repo else []
        return {"total": len(items), "items": items}

    @app.get("/api/alerts")
    async def alerts(limit: int = 50):
        alert_engine = di.get("alert")
        return {"items": alert_engine.get_history(limit) if alert_engine else []}

    @app.get("/api/plugins")
    async def plugins(mode: str = "user"):
        plugin_mgr = di.get("plugin_mgr")
        if not plugin_mgr:
            return {"active": None, "list": []}
        if mode == "admin":
            return {
                "active": plugin_mgr.active.plugin_id if plugin_mgr.active else None,
                "list": [
                    {"id": p.plugin_id, "name": p.plugin_name, "version": p.plugin_version}
                    for p in plugin_mgr.plugins.values()
                ]
            }
        else:
            return {
                "active": plugin_mgr.active.plugin_id if plugin_mgr.active else None,
                "list": []
            }

    @app.websocket("/ws")
    async def ws_endpoint(ws: WebSocket):
        await ws.accept()
        try:
            while True:
                msg = await ws.receive_text()
                await ws.send_json({"echo": msg, "time": time.time()})
        except:
            pass

    return app