import cv2

class Renderer:
    @staticmethod
    def draw(frame, detections: list):
        for d in detections:
            x1, y1, x2, y2 = map(int, d["box"])
            color = Renderer._hex2bgr(d.get("color", "#FFFFFF"))
            thickness = 3 if d.get("style") == "bold" else 2

            if d.get("style") == "dashed":
                Renderer._dashed(frame, (x1, y1), (x2, y2), color, thickness)
            else:
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)

            label = f"{d.get('label', '')} {d.get('confidence', 0):.2f}"
            cv2.putText(frame, label, (x1, max(y1 - 5, 15)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        return frame

    @staticmethod
    def _hex2bgr(h: str) -> tuple:
        h = h.lstrip("#")
        return (int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16))

    @staticmethod
    def _dashed(img, p1, p2, color, t=1, g=10):
        x1, y1 = p1; x2, y2 = p2
        for i in range(x1, x2, g * 2):
            cv2.line(img, (i, y1), (min(i + g, x2), y1), color, t)
            cv2.line(img, (i, y2), (min(i + g, x2), y2), color, t)
        for i in range(y1, y2, g * 2):
            cv2.line(img, (x1, i), (x1, min(i + g, y2)), color, t)
            cv2.line(img, (x2, i), (x2, min(i + g, y2)), color, t)
