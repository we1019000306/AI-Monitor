import cv2, threading

class Streamer:
    def __init__(self):
        self._streams = {}

    def create(self, name: str):
        self._streams[name] = {"frame": None, "lock": threading.Lock()}

    def update(self, name: str, frame):
        s = self._streams.get(name)
        if s:
            with s["lock"]:
                s["frame"] = frame.copy() if frame is not None else None

    def get_jpeg(self, name: str) -> bytes:
        s = self._streams.get(name)
        if s and s["frame"] is not None:
            with s["lock"]:
                _, jpg = cv2.imencode(".jpg", s["frame"], [cv2.IMWRITE_JPEG_QUALITY, 80])
            return jpg.tobytes()
        return None

    def close(self, name: str = None):
        if name:
            self._streams.pop(name, None)
        else:
            self._streams.clear()
