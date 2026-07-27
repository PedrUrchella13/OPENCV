from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

import numpy as np


class BaseDetector(ABC):
    """Interface para qualquer detector de objetos."""

    @abstractmethod
    def detect(self, frame: np.ndarray) -> list[dict[str, Any]]:
        """Retorna uma lista de detecções em um frame."""


class ObjectDetector(BaseDetector):
    """Implementação base para qualquer detector que use um modelo."""

    def __init__(self, model_path: str | Path | None = None, confidence: float = 0.5) -> None:
        self.model_path = str(model_path) if model_path is not None else "yolo11n.pt"
        self.confidence = confidence
        self._model: Any | None = None

    def _load_model(self) -> Any:
        """Carrega o modelo de forma lazy."""

        if self._model is None:
            from ultralytics import YOLO

            self._model = YOLO(self.model_path)
        return self._model

    def _convert_predictions(self, predictions: Any) -> list[dict[str, Any]]:
        """Converte as saídas do modelo para um formato padronizado."""

        detections: list[dict[str, Any]] = []
        for result in predictions:
            boxes = getattr(result, "boxes", None)
            if boxes is None:
                continue

            data = boxes.data.cpu().numpy()
            for box in data:
                x_min, y_min, x_max, y_max, score, class_id = box
                if int(class_id) != 0:
                    continue

                detections.append(
                    {
                        "x_min": int(round(float(x_min))),
                        "y_min": int(round(float(y_min))),
                        "x_max": int(round(float(x_max))),
                        "y_max": int(round(float(y_max))),
                        "confidence": float(score),
                        "class_id": int(class_id),
                        "label": "person",
                    }
                )
        return detections

    def detect(self, frame: np.ndarray) -> list[dict[str, Any]]:
        model = self._load_model()
        predictions = model(frame, conf=self.confidence)
        return self._convert_predictions(predictions)
