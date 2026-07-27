from __future__ import annotations

from tracker.centroid_tracker import CentroidTracker


def test_centroid_tracker_assigns_ids_and_tracks_movement() -> None:
    tracker = CentroidTracker(max_disappeared=2, max_distance=80)

    first_frame = [{"x_min": 10, "y_min": 20, "x_max": 30, "y_max": 40}]
    second_frame = [{"x_min": 20, "y_min": 30, "x_max": 40, "y_max": 50}]

    first_result = tracker.update(first_frame)
    second_result = tracker.update(second_frame)

    assert first_result[0]["track_id"] == 1
    assert second_result[0]["track_id"] == 1
    assert second_result[0]["x_min"] == 20
