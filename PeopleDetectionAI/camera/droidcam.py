from __future__ import annotations

from .camera import OpenCVCamera


class DroidCamCamera(OpenCVCamera):
    """Adapter para uma câmera transmitida via DroidCam."""

    def __init__(self, source: str | int, name: str = "DroidCam", width: int = 640, height: int = 480) -> None:
        super().__init__(source=source, name=name, width=width, height=height)
