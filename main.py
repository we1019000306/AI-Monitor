"""AI-Monitor v6.0 入口"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from aimon.lifecycle import Lifecycle

if __name__ == "__main__":
    app = Lifecycle()
    try:
        app.start()
        print("\n✅ AI-Monitor v6.0 已启动")
        print("📡 http://localhost:9527")
        print("📡 ws://localhost:9527/ws")
        app.wait()
    except KeyboardInterrupt:
        print("\n⏹ 停止中...")
    finally:
        app.stop()
