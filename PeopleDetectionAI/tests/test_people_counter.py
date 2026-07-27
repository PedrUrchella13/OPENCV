from __future__ import annotations

from counter.people_counter import PeopleCounter


def test_people_counter_increments_when_track_crosses_line() -> None:
    counter = PeopleCounter(line_position=50, direction="down")

    first_pass = [{"track_id": 1, "centroid": (10, 40)}]
    second_pass = [{"track_id": 1, "centroid": (10, 60)}]

    counter.update(first_pass)
    counter.update(second_pass)

    assert counter.count == 1
