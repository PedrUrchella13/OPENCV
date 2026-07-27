from __future__ import annotations

import numpy as np

from ui.interface import PeopleDetectionUI


def test_people_detection_ui_initializes() -> None:
    ui = PeopleDetectionUI(window_title="Test", width=800, height=600)
    frame = np.zeros((10, 10, 3), dtype=np.uint8)
    ui.set_frame(frame, status="Test", summary="Resumo")
    assert ui.status_var.get() == "Test"
    ui.root.destroy()
