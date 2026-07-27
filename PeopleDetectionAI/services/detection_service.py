from __future__ import annotations

from typing import Any

import numpy as np

from detector.object_detector import BaseDetector


class DetectionService:
    """Orquestra a etapa de detecção de objetos."""

    def __init__(self, detector: BaseDetector) -> None:
        self.detector = detector

    def process_frame(self, frame: np.ndarray) -> list[dict[str, Any]]:
        return self.detector.detect(frame)
