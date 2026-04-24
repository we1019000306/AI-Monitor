from fastapi import APIRouter
router = APIRouter(prefix="/api", tags=["alert"])

@router.get("/alerts")
async def alerts(limit: int = 50):
    from aimon.core.di import DIContainer
    engine = DIContainer().get("alert")
    return {"items": engine.get_history(limit) if engine else []}
