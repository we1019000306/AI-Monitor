import os, threading, gc
from aimon.ai.device import DeviceSelector
from aimon.common.logger import Logger

class InferenceEngine:
    def __init__(self):
        self._models = {}
        self._device = DeviceSelector.detect()
        self._lk = threading.Lock()
        self._log = Logger()

    @property
    def device(self) -> str:
        return self._device

    def load_yolo(self, name: str, path: str):
        if not os.path.exists(path):
            self._log.warn(f"模型不存在: {path}")
            return None
        try:
            from ultralytics import YOLO
            with self._lk:
                if name not in self._models:
                    dev = "cuda" if self._device == "cuda" else "cpu"
                    self._models[name] = YOLO(path).to(dev)
                    self._log.info(f"已加载: {name} -> {dev}")
            return self._models[name]
        except Exception as e:
            self._log.err(f"加载失败: {e}")
            return None

    def load_ocr(self):
        try:
            import easyocr
            return easyocr.Reader(['ch_sim', 'en'], gpu=self._device == "cuda", verbose=False)
        except Exception as e:
            self._log.err(f"OCR失败: {e}")
            return None

    def detect(self, model_name: str, frame, conf: float = 0.25):
        model = self._models.get(model_name)
        if model is None:
            return []
        return model(frame, conf=conf, verbose=False)

    def clear_cache(self):
        if self._device == "cuda":
            import torch
            torch.cuda.empty_cache()
        gc.collect()

    def unload(self, name: str):
        self._models.pop(name, None)
        self.clear_cache()
