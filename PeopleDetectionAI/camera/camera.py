from __future__ import annotations

from abc import ABC
from typing import Protocol

import cv2
import numpy as np


class CameraProtocol(Protocol):
    """Contrato mínimo esperado para qualquer fonte de vídeo."""

    def open(self) -> bool:
        ...

    def read(self) -> tuple[bool, np.ndarray | None]:
        ...

    def release(self) -> None:
        ...


class BaseCamera(ABC):
    """Classe base para abstrair diferentes fontes de vídeo."""

    def __init__(self, source: str | int, name: str = "camera", width: int = 640, height: int = 480) -> None:
        self.source = source
        self.name = name
        self.width = width
        self.height = height
        self.capture: cv2.VideoCapture | None = None

    def open(self) -> bool:
        self.capture = cv2.VideoCapture(self.source)
        if not self.capture.isOpened():
            return False

        self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        return True

    def read(self) -> tuple[bool, np.ndarray | None]:
        if self.capture is None:
            return False, None

        success, frame = self.capture.read()
        if not success or frame is None:
            return False, None
        return True, frame

    def release(self) -> None:
        if self.capture is not None:
            self.capture.release()
            self.capture = None


class OpenCVCamera(BaseCamera):
    """Implementação simples para câmera local ou webcam."""

    def __init__(self, source: str | int = 0, name: str = "OpenCV Camera", width: int = 640, height: int = 480) -> None:
        super().__init__(source=source, name=name, width=width, height=height)


def create_camera(source: str | int, backend: str = "opencv", name: str = "camera", width: int = 640, height: int = 480) -> BaseCamera:
    """Cria uma câmera com base no backend informado."""

    normalized_backend = backend.lower()
    if isinstance(source, str) and source.isdigit():
        source = int(source)

    if normalized_backend == "droidcam":
        from .droidcam import DroidCamCamera

        return DroidCamCamera(source=source, name=name, width=width, height=height)

    return OpenCVCamera(source=source, name=name, width=width, height=height)
