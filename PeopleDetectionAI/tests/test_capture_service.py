from __future__ import annotations

import numpy as np

from services.capture_service import CaptureService


class FakeCamera:
    def __init__(self, frames: list[np.ndarray]) -> None:
        self.frames = frames
        self.opened = False

    def open(self) -> bool:
        self.opened = True
        return True

    def read(self) -> tuple[bool, np.ndarray | None]:
        if not self.frames:
            return False, None
        return True, self.frames.pop(0)

    def release(self) -> None:
        self.opened = False


def test_capture_service_resizes_frame() -> None:
    fake_camera = FakeCamera([np.zeros((20, 40, 3), dtype=np.uint8)])
    service = CaptureService(fake_camera, frame_width=10, frame_height=20)

    assert service.start() is True
    success, frame = service.read_frame()

    assert success is True
    assert frame is not None
    assert frame.shape == (20, 10, 3)
    service.stop()
