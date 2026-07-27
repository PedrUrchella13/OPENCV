from __future__ import annotations

from pathlib import Path

from .face_detector import FaceDetector
from .object_detector import BaseDetector
from .people_detector import PeopleDetector


def build_detector(detector_type: str, model_path: str | Path | None = None, confidence: float = 0.5) -> BaseDetector:
    """Cria um detector com base no tipo informado."""

    detector_type = detector_type.lower()
    if detector_type == "people":
        return PeopleDetector(model_path=model_path, confidence=confidence)
    if detector_type == "face":
        return FaceDetector(model_path=model_path, confidence=confidence)
    raise ValueError(f"Tipo de detector não suportado: {detector_type}")
