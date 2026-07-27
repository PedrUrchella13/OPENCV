from __future__ import annotations

import numpy as np

from detector.face_detector import FaceDetector


def test_face_detector_returns_empty_when_cascade_is_unavailable(tmp_path) -> None:
    detector = FaceDetector(model_path=str(tmp_path / "missing.xml"), confidence=0.7)
    detections = detector.detect(np.zeros((100, 100, 3), dtype=np.uint8))
    assert detections == []
