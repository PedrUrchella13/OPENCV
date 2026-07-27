from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

from .object_detector import ObjectDetector


class PeopleDetector(ObjectDetector):
    """Detector de pessoas com base em YOLO."""

    def __init__(self, model_path: str | Path | None = None, confidence: float = 0.5) -> None:
        super().__init__(model_path=model_path, confidence=confidence)

    def detect(self, frame: np.ndarray) -> list[dict[str, Any]]:
        """Executa a detecção de pessoas no frame fornecido."""

        try:
            model = self._load_model()
            predictions = model(frame, conf=self.confidence, stream=False, classes=[0], imgsz=640)
            return self._convert_predictions(predictions)
        except Exception:
            return []
