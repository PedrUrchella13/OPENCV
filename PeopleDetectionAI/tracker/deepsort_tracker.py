from __future__ import annotations

from typing import Any

from .centroid_tracker import CentroidTracker


class DeepSortTracker(CentroidTracker):
    """Tracker placeholder baseado em DeepSORT, usando a mesma lógica de associação com IDs estáveis."""

    def __init__(self, max_disappeared: int = 10, max_distance: int = 80) -> None:
        super().__init__(max_disappeared=max_disappeared, max_distance=max_distance)
