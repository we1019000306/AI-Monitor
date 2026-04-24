from aimon.core.bus import Event
from aimon.common.logger import Logger

class DetectionPipeline:
    def __init__(self, bus, engine, plugin_config: dict):
        self._bus = bus
        self._engine = engine
        self._config = plugin_config
        self._log = Logger()

    def process(self, frame, camera_id: str = "") -> list:
        model = self._engine._models.get("detector")
        if model is None:
            return []

        results = model(frame, conf=0.25, verbose=False)
        detections = []

        for r in results:
            if r.boxes is None:
                continue
            for box in r.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].tolist()
                cls_info = None

                for name, info in self._config.get("DETECTION_CLASSES", {}).items():
                    if info.get("id") == cls_id:
                        cls_info = {"name": name, **info}
                        break

                if cls_info:
                    detections.append({
                        "class_id": cls_id, "class_name": cls_info["name"],
                        "confidence": conf, "box": xyxy,
                        "color": cls_info.get("color", "#FFF"),
                        "label": cls_info.get("label", ""),
                        "style": cls_info.get("style", "solid"),
                        "alert": cls_info.get("alert"),
                    })

        if detections:
            self._bus.emit(Event.DETECTION_DONE, {"camera_id": camera_id, "detections": detections, "count": len(detections)})

        return detections
