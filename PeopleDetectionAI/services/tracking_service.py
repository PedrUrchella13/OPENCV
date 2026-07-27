from __future__ import annotations

from typing import Any

from tracker.centroid_tracker import CentroidTracker


class TrackingService:
    """Orquestra a etapa de rastreamento."""

    def __init__(self, tracker: CentroidTracker) -> None:
        self.tracker = tracker

    def update(self, detections: list[dict[str, Any]]) -> list[dict[str, Any]]:
        detections = self.tracker.update(detections)
        return [{"id": detection.id, **detection} for detection in detections]
