from __future__ import annotations

from typing import Any

import cv2
import numpy as np


def draw_detections(frame: np.ndarray, detections: list[dict[str, Any]]) -> np.ndarray:
    """Desenha retângulos simples para cada detecção e exibe o ID do track quando disponível."""

    result = frame.copy()
    for detection in detections:
        x_min = int(detection.get("x_min", 0))
        y_min = int(detection.get("y_min", 0))
        x_max = int(detection.get("x_max", x_min))
        y_max = int(detection.get("y_max", y_min))
        label = str(detection.get("label", "object"))
        color = (0, 255, 0)
        if label == "face":
            color = (255, 0, 0)
        cv2.rectangle(result, (x_min, y_min), (x_max, y_max), color, 2)

        track_id = detection.get("track_id")
        if track_id is not None:
            cv2.putText(result, f"T{track_id}", (x_min, max(10, y_min - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        elif label == "face":
            cv2.putText(result, "Face", (x_min, max(10, y_min - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
    return result


def draw_counter(frame: np.ndarray, count: int) -> np.ndarray:
    """Desenha um contador de pessoas na imagem."""

    result = frame.copy()
    cv2.putText(result, f"Pessoas: {count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    return result


def draw_status_overlay(frame: np.ndarray, camera_name: str, fps: float, width: int, height: int) -> np.ndarray:
    """Desenha um overlay informativo com dados de câmera e desempenho."""

    result = frame.copy()
    cv2.putText(result, f"Câmera: {camera_name}", (10, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    cv2.putText(result, f"FPS: {fps:.1f}", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    cv2.putText(result, f"Resolução: {width}x{height}", (10, 105), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    return result


def draw_metrics_overlay(frame: np.ndarray, metrics_lines: list[str]) -> np.ndarray:
    """Desenha um quadro compacto com métricas operacionais."""

    result = frame.copy()
    overlay_width = 280
    overlay_height = 22 + 22 * len(metrics_lines)
    x0 = max(0, result.shape[1] - overlay_width - 10)
    y0 = max(0, result.shape[0] - overlay_height - 10)
    x1 = result.shape[1] - 10
    y1 = result.shape[0] - 10

    cv2.rectangle(result, (x0, y0), (x1, y1), (20, 20, 20), -1)
    cv2.rectangle(result, (x0, y0), (x1, y1), (255, 255, 255), 1)

    for index, line in enumerate(metrics_lines):
        cv2.putText(result, line, (x0 + 10, y0 + 20 + index * 22), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    return result
