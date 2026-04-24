import cv2, time, platform
from aimon.common.logger import Logger

class CameraManager:
    def __init__(self):
        self._cameras = {}
        self._log = Logger()

    def add(self, cam_id: str, source, label: str = "") -> bool:
        try:
            if platform.system() == "Darwin":
                cap = cv2.VideoCapture(source, cv2.CAP_AVFOUNDATION)
            elif platform.system() == "Windows":
                cap = cv2.VideoCapture(source, cv2.CAP_DSHOW)
            else:
                cap = cv2.VideoCapture(source, cv2.CAP_V4L2)

            if cap.isOpened():
                self._cameras[cam_id] = {"cap": cap, "label": label, "fps": 0, "last": time.time()}
                self._log.info(f"摄像头: {cam_id} ({label})")
                return True
            return False
        except Exception as e:
            self._log.err(f"摄像头失败: {e}")
            return False

    def read(self, cam_id: str):
        cam = self._cameras.get(cam_id)
        if cam is None:
            return None
        try:
            ret, frame = cam["cap"].read()
            if ret:
                now = time.time()
                cam["fps"] = 1.0 / max(now - cam["last"], 0.001)
                cam["last"] = now
                return frame
        except: pass
        return None

    def read_all(self) -> dict:
        return {cid: self.read(cid) for cid in self._cameras}

    def list_all(self) -> list:
        return [{"id": cid, "label": c["label"], "fps": round(c["fps"], 1)} for cid, c in self._cameras.items()]

    def remove(self, cam_id: str):
        cam = self._cameras.pop(cam_id, None)
        if cam:
            cam["cap"].release()

    def close(self):
        for cam in self._cameras.values():
            cam["cap"].release()
        self._cameras.clear()
