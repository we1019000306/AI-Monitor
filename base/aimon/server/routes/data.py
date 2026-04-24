from fastapi import APIRouter
router = APIRouter(prefix="/api", tags=["data"])

@router.get("/status")
async def status():
    from aimon.core.di import DIContainer
    repo = DIContainer().get("repo")
    return {"status": "running", "data_count": repo.count() if repo else 0}

@router.get("/projects")
async def projects():
    from aimon.core.di import DIContainer
    repo = DIContainer().get("repo")
    items = repo.all() if repo else []
    return {"total": len(items), "items": items}

@router.get("/health")
async def health():
    import psutil, platform, time
    return {
        "status": "ok", "time": time.time(),
        "cpu": psutil.cpu_percent(), "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent, "platform": platform.platform()
    }
