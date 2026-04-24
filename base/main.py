"""AI-Monitor 底座入口"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

PROJECT_DIR = os.environ.get("PROJECT_DIR", "../projects/demo_company")
PROJECT_NAME = os.environ.get("PROJECT_NAME", "demo")
PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), PROJECT_DIR))

from aimon.lifecycle import Lifecycle

if __name__ == "__main__":
    app = Lifecycle(PROJECT_DIR, PROJECT_NAME)
    try:
        app.start()
        print("\n已启动: http://localhost:9527")
        app.wait()
    except KeyboardInterrupt:
        print("\n停止中...")
    finally:
        app.stop()
