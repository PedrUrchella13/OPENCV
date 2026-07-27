from __future__ import annotations

import numpy as np

from detector.people_detector import PeopleDetector


class FakeModel:
    def __call__(self, frame, conf=0.5, stream=False, classes=None, imgsz=640):
        return [
            type(
                "Result",
                (),
                {
                    "boxes": type(
                        "Boxes",
                        (),
                        {
                            "data": type(
                                "Data",
                                (),
                                {"cpu": lambda self: type("Cpu", (), {"numpy": lambda self: np.array([[10, 20, 100, 200, 0.95, 0]])})()},
                            )()
                        },
                    )()
                },
            )
        ]


def test_people_detector_converts_predictions_to_detections(monkeypatch) -> None:
    detector = PeopleDetector(confidence=0.6)
    monkeypatch.setattr(detector, "_load_model", lambda: FakeModel())

    detections = detector.detect(np.zeros((100, 100, 3), dtype=np.uint8))

    assert len(detections) == 1
    assert detections[0]["label"] == "person"
    assert detections[0]["confidence"] == 0.95
    assert detections[0]["x_min"] == 10
