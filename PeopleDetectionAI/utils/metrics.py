from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter


@dataclass
class RuntimeMetrics:
    """Coletor simples de métricas em tempo de execução para o pipeline de vídeo."""

    frame_count: int = 0
    total_people_count: int = 0
    total_detections: int = 0
    total_processing_time: float = 0.0
    _frame_started_at: float | None = field(default=None, init=False, repr=False)
    _last_processing_time: float = field(default=0.0, init=False, repr=False)

    def begin_frame(self) -> None:
        self._frame_started_at = perf_counter()

    def end_frame(self, people_count: int, detections_count: int) -> None:
        now = perf_counter()
        if self._frame_started_at is not None:
            self._last_processing_time = now - self._frame_started_at
            self.total_processing_time += self._last_processing_time
        else:
            self._last_processing_time = 0.0
        self._frame_started_at = None
        self.frame_count += 1
        self.total_people_count = people_count
        self.total_detections = detections_count

    @property
    def last_processing_time_ms(self) -> float:
        return self._last_processing_time * 1000.0

    @property
    def average_processing_time_ms(self) -> float:
        if self.frame_count <= 0:
            return 0.0
        return (self.total_processing_time / self.frame_count) * 1000.0

    @property
    def average_fps(self) -> float:
        if self.total_processing_time <= 0:
            return 0.0
        return self.frame_count / self.total_processing_time

    def summary_lines(self, camera_name: str) -> list[str]:
        return [
            f"Câmera: {camera_name}",
            f"FPS médio: {self.average_fps:.1f}",
            f"Tempo médio: {self.average_processing_time_ms:.1f} ms",
            f"Tempo último frame: {self.last_processing_time_ms:.1f} ms",
            f"Pessoas: {self.total_people_count}",
            f"Detecções: {self.total_detections}",
        ]

    def summary_text(self, camera_name: str) -> str:
        return "\n".join(self.summary_lines(camera_name))
