from __future__ import annotations

from typing import Any

import numpy as np

from .drawing import draw_counter, draw_detections, draw_metrics_overlay, draw_status_overlay


class Dashboard:
    """Componente de renderização responsável pela camada de visualização."""

    def render(
        self,
        frame: np.ndarray,
        detections: list[dict[str, Any]] | None = None,
        count: int = 0,
        camera_name: str = "camera",
        fps: float = 0.0,
        metrics_lines: list[str] | None = None,
    ) -> np.ndarray:
        rendered = draw_detections(frame, detections or [])
        rendered = draw_counter(rendered, count)
        rendered = draw_status_overlay(rendered, camera_name, fps, frame.shape[1], frame.shape[0])
        if metrics_lines:
            rendered = draw_metrics_overlay(rendered, metrics_lines)
        return rendered
