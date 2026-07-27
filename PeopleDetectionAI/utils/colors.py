from __future__ import annotations

from typing import Tuple


def get_color(index: int) -> Tuple[int, int, int]:
    """Retorna uma cor BGR a partir de um índice."""

    palette = [
        (255, 0, 0),
        (0, 255, 0),
        (0, 0, 255),
        (255, 255, 0),
        (255, 0, 255),
        (0, 255, 255),
    ]
    return palette[index % len(palette)]
