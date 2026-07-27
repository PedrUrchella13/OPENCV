from __future__ import annotations

from utils.metrics import RuntimeMetrics


def test_runtime_metrics_tracks_summary() -> None:
    metrics = RuntimeMetrics()
    metrics.begin_frame()
    metrics.end_frame(people_count=3, detections_count=5)

    assert metrics.frame_count == 1
    assert metrics.total_people_count == 3
    assert metrics.total_detections == 5
    assert metrics.average_processing_time_ms >= 0.0
    assert "Câmera: Main" in metrics.summary_text("Main")
