from __future__ import annotations

from math import hypot
from typing import Any


class CentroidTracker:
    """Tracker simples baseado em centroides para associar detecções entre frames."""

    def __init__(self, max_disappeared: int = 10, max_distance: int = 80) -> None:
        self.max_disappeared = max_disappeared
        self.max_distance = max_distance
        self.next_track_id = 1
        self.objects: dict[int, tuple[float, float]] = {}
        self.disappeared: dict[int, int] = {}

    def _compute_centroid(self, detection: dict[str, Any]) -> tuple[float, float]:
        x_min = float(detection.get("x_min", 0))
        y_min = float(detection.get("y_min", 0))
        x_max = float(detection.get("x_max", x_min))
        y_max = float(detection.get("y_max", y_min))
        return (x_min + x_max) / 2.0, (y_min + y_max) / 2.0

    def update(self, detections: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if not detections:
            for track_id in list(self.objects.keys()):
                self.disappeared[track_id] = self.disappeared.get(track_id, 0) + 1
                if self.disappeared[track_id] > self.max_disappeared:
                    del self.objects[track_id]
                    del self.disappeared[track_id]
            return []

        new_centroids = [self._compute_centroid(detection) for detection in detections]

        if not self.objects:
            for detection, centroid in zip(detections, new_centroids, strict=False):
                track_id = self.next_track_id
                self.next_track_id += 1
                self.objects[track_id] = centroid
                self.disappeared[track_id] = 0
                tracked_detection = dict(detection)
                tracked_detection["track_id"] = track_id
                tracked_detection["centroid"] = centroid
                tracked_detection["active"] = True
                detection.update(tracked_detection)
            return [dict(detection) for detection in detections]

        object_ids = list(self.objects.keys())
        object_centroids = list(self.objects.values())
        assignment: list[tuple[int, int]] = []

        for index, centroid in enumerate(new_centroids):
            best_distance = float("inf")
            best_object_id: int | None = None
            for object_id, previous_centroid in zip(object_ids, object_centroids, strict=False):
                distance = hypot(centroid[0] - previous_centroid[0], centroid[1] - previous_centroid[1])
                if distance < best_distance and distance <= self.max_distance:
                    best_distance = distance
                    best_object_id = object_id
            if best_object_id is not None:
                assignment.append((best_object_id, index))
                object_ids.remove(best_object_id)
                object_centroids.remove(self.objects[best_object_id])

        matched_object_ids = {object_id for object_id, _ in assignment}
        matched_detection_indexes = {index for _, index in assignment}

        updated_detections: list[dict[str, Any]] = []
        for index, detection in enumerate(detections):
            if index in matched_detection_indexes:
                object_id = next(object_id for object_id, match_index in assignment if match_index == index)
                centroid = new_centroids[index]
                self.objects[object_id] = centroid
                self.disappeared[object_id] = 0
                tracked_detection = dict(detection)
                tracked_detection["track_id"] = object_id
                tracked_detection["centroid"] = centroid
                tracked_detection["active"] = True
                updated_detections.append(tracked_detection)
            else:
                track_id = self.next_track_id
                self.next_track_id += 1
                self.objects[track_id] = new_centroids[index]
                self.disappeared[track_id] = 0
                tracked_detection = dict(detection)
                tracked_detection["track_id"] = track_id
                tracked_detection["centroid"] = new_centroids[index]
                tracked_detection["active"] = True
                updated_detections.append(tracked_detection)

        for object_id in list(self.objects.keys()):
            if object_id not in matched_object_ids:
                self.disappeared[object_id] = self.disappeared.get(object_id, 0) + 1
                if self.disappeared[object_id] > self.max_disappeared:
                    del self.objects[object_id]
                    del self.disappeared[object_id]

        return updated_detections
