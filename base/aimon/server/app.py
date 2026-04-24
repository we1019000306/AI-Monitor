import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from .routes.data import router as data_router
from .routes.alert import router as alert_router
from .routes.upload import router as upload_router

def create_app(di):
    app = FastAPI(title="AI-Monitor")
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
    app.include_router(data_router)
    app.include_router(alert_router)
    app.include_router(upload_router)

    @app.get("/")
    async def index():
        project_dir = os.environ.get("PROJECT_DIR", "../projects/demo_company")
        web_path = os.path.join(project_dir, "web", "index.html")
        if os.path.exists(web_path):
            return FileResponse(web_path)
        return {"message": "AI-Monitor API", "docs": "/docs"}

    return app
