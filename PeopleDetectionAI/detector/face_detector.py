from __future__ import annotations

from pathlib import Path
from typing import Any

import cv2
import numpy as np

from .object_detector import ObjectDetector


class FaceDetector(ObjectDetector):
    """Detector de rostos com Haar Cascade do OpenCV."""

    def __init__(self, model_path: str | Path | None = None, confidence: float = 0.5) -> None:
        super().__init__(model_path=model_path, confidence=confidence)
        self._cascade: Any | None = None

    def _load_cascade(self) -> Any:
        if self._cascade is None:
            model_path = self.model_path or "haarcascade_frontalface_default.xml"
            if not Path(model_path).exists():
                fallback_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
                if fallback_path.exists():
                    model_path = str(fallback_path)
                else:
                    return None
            self._cascade = cv2.CascadeClassifier(model_path)
        return self._cascade

    def detect(self, frame: np.ndarray) -> list[dict[str, Any]]:
        if frame.ndim != 3:
            return []

        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cascade = self._load_cascade()
        if cascade is None or not hasattr(cascade, "detectMultiScale") or cascade.empty():
            return []

        detections = cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        return [
            {
                "x_min": int(x),
                "y_min": int(y),
                "x_max": int(x + w),
                "y_max": int(y + h),
                "confidence": float(self.confidence),
                "class_id": 0,
                "label": "face",
            }
            for x, y, w, h in detections
        ]
