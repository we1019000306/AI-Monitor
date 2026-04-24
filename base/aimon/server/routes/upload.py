import os, shutil, importlib.util, time
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api", tags=["upload"])
ALLOWED_EXT = {".xlsx", ".xls", ".json", ".csv"}
MAX_SIZE = 200 * 1024 * 1024

def _safe_name(name: str) -> str:
    import re
    return re.sub(r'[<>:"/\\|?*]', '_', name)

@router.post("/upload")
async def upload_excel(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXT:
        return JSONResponse({"ok": False, "error": f"不支持格式: {ext}"}, status_code=400)

    project_dir = os.environ.get("PROJECT_DIR", "../projects/demo_company")
    project_name = os.environ.get("PROJECT_NAME", "demo")
    data_dir = os.path.join(project_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    ts = time.strftime("%Y%m%d_%H%M%S")
    filename = f"{ts}_{_safe_name(file.filename)}"
    filepath = os.path.join(data_dir, filename)

    size = 0
    with open(filepath, "wb") as f:
        while chunk := await file.read(8192):
            size += len(chunk)
            if size > MAX_SIZE:
                os.remove(filepath)
                return JSONResponse({"ok": False, "error": "文件超过200MB"}, status_code=400)
            f.write(chunk)

    parser_path = os.path.join(project_dir, "parser", "parser.py")
    if not os.path.exists(parser_path):
        return JSONResponse({"ok": False, "error": "解析器不存在"})

    try:
        spec = importlib.util.spec_from_file_location("project_parser", parser_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if not hasattr(mod, "parse"):
            return JSONResponse({"ok": False, "error": "解析器缺少parse函数"})
        items = mod.parse(filepath)
        from aimon.core.di import DIContainer
        repo = DIContainer().get("repo")
        if repo:
            repo.load_from_parser(items)
            repo.persist(os.path.join(project_dir, "data", "_backup.json"))
        return JSONResponse({"ok": True, "filename": filename, "count": len(items), "project": project_name})
    except Exception as e:
        return JSONResponse({"ok": False, "error": str(e)})

@router.get("/files")
async def list_files():
    project_dir = os.environ.get("PROJECT_DIR", "../projects/demo_company")
    data_dir = os.path.join(project_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    files = [f for f in os.listdir(data_dir) if not f.startswith("_") and f.endswith(tuple(ALLOWED_EXT))]
    return {"files": files}
