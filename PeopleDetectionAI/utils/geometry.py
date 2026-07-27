from __future__ import annotations

from typing import Tuple


def calculate_centroid(x_min: int, y_min: int, x_max: int, y_max: int) -> Tuple[int, int]:
    """Calcula o centro de um retângulo."""

    center_x = (x_min + x_max) // 2
    center_y = (y_min + y_max) // 2
    return center_x, center_y
