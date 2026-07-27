from .centroid_tracker import CentroidTracker
from .deepsort_tracker import DeepSortTracker


def build_tracker(tracker_type: str, max_disappeared: int = 10, max_distance: int = 80) -> CentroidTracker | DeepSortTracker:
    """Cria um tracker com base no tipo informado."""

    tracker_type = tracker_type.lower()
    if tracker_type == "centroid":
        return CentroidTracker(max_disappeared=max_disappeared, max_distance=max_distance)
    if tracker_type == "deepsort":
        return DeepSortTracker(max_disappeared=max_disappeared, max_distance=max_distance)
    raise ValueError(f"Tipo de tracker não suportado: {tracker_type}")


__all__ = ["CentroidTracker", "DeepSortTracker", "build_tracker"]
