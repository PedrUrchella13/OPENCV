from __future__ import annotations

import time


class FpsCounter:
    """Contador simples de FPS."""

    def __init__(self) -> None:
        self.start_time = time.perf_counter()
        self.frame_count = 0

    def update(self) -> float:
        self.frame_count += 1
        elapsed = time.perf_counter() - self.start_time
        if elapsed <= 0:
            return 0.0
        return self.frame_count / elapsed
