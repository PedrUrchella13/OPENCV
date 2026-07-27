from __future__ import annotations

from typing import Any

from counter.people_counter import PeopleCounter


class CounterService:
    """Orquestra a etapa de contagem de pessoas."""

    def __init__(self, counter: PeopleCounter) -> None:
        self.counter = counter

    def update(self, detections: list[dict[str, Any]]) -> int:
        return self.counter.update(detections)
