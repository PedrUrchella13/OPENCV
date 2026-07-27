from __future__ import annotations

import cv2
import numpy as np

from camera.camera import CameraProtocol
from utils.logger import setup_logger


class CaptureService:
    """Orquestra a abertura, leitura e encerramento da captura de vídeo."""

    def __init__(self, camera: CameraProtocol, frame_width: int = 640, frame_height: int = 480, logger=None) -> None:
        self.camera = camera
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.logger = logger or setup_logger("capture_service")

    def start(self) -> bool:
        """Abre a câmera e retorna se a conexão foi estabelecida."""

        opened = self.camera.open()
        if not opened:
            self.logger.error("Falha ao abrir a fonte de vídeo.")
        else:
            self.logger.info("Fonte de vídeo aberta com sucesso.")
        return opened

    def read_frame(self) -> tuple[bool, np.ndarray | None]:
        """Lê um frame e o redimensiona para o tamanho configurado."""

        success, frame = self.camera.read()
        if not success or frame is None:
            return False, None

        resized_frame = cv2.resize(frame, (self.frame_width, self.frame_height))
        return True, resized_frame

    def stop(self) -> None:
        """Libera os recursos da câmera."""

        self.camera.release()
        self.logger.info("Fonte de vídeo liberada.")
