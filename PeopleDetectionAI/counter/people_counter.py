from __future__ import annotations

from typing import Any


class PeopleCounter:
    """Contador de pessoas baseado em uma linha virtual."""

    def __init__(self, line_position: int = 240, direction: str = "down") -> None:
        self.line_position = line_position
        self.direction = direction.lower()
        self.count = 0
        self._tracked_ids: set[int] = set()
        self._crossed_ids: set[int] = set()

    def update(self, detections: list[dict[str, Any]]) -> int:
        for detection in detections:
            track_id = detection.get("track_id")
            if track_id is None:
                continue

            centroid = detection.get("centroid")
            if centroid is None:
                continue

            _, y_position = centroid
            if self.direction == "down":
                if y_position < self.line_position:
                    self._tracked_ids.add(track_id)
                elif track_id in self._tracked_ids and track_id not in self._crossed_ids:
                    self.count += 1
                    self._crossed_ids.add(track_id)
            elif self.direction == "up":
                if y_position > self.line_position:
                    self._tracked_ids.add(track_id)
                elif track_id in self._tracked_ids and track_id not in self._crossed_ids:
                    self.count += 1
                    self._crossed_ids.add(track_id)

        return self.count
