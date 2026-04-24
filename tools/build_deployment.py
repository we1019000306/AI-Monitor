"""部署包生成"""
import os, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def build(project_name):
    src_project = os.path.join(ROOT, "projects", project_name)
    src_base = os.path.join(ROOT, "base")
    dst = os.path.join(ROOT, "deployments", project_name)

    if not os.path.exists(src_project):
        print(f"项目不存在: {project_name}"); return
    if os.path.exists(dst): shutil.rmtree(dst)
    os.makedirs(dst)

    shutil.copytree(src_base, os.path.join(dst, "base"), ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(src_project, os.path.join(dst, "project"))

    with open(os.path.join(dst, "start.bat"), "w", encoding="utf-8") as f:
        f.write(f"""@echo off
chcp 65001 >nul
title {project_name}
echo ==============================
echo   {project_name}
echo ==============================
set PROJECT_DIR=project
set PROJECT_NAME={project_name}
cd base
python main.py
pause
""")
    print(f"已生成: {dst}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python build_deployment.py <项目名>")
    else:
        build(sys.argv[1])
