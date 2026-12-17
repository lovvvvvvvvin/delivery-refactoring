import pytest

from service import calculate_delivery


@pytest.mark.parametrize(
    "weight,distance,kind,vip,expected",
    [
        (5, 10, "1", False, (1200, "standard")),
        (5, 10, "1", True, (1080, "standard")),
        (5, 10, "2", False, (2150, "express")),
        (5, 10, "3", False, (5100, "international")),
        (5, 10, "4", False, (450, "pickup")),
        (20, 10, "1", False, (2700, "standard")),
        (21, 10, "1", False, (3800, "standard")),
        (0.5, 1, "1", False, (570, "standard")),
    ],
)
def test_calculate_delivery(weight, distance, kind, vip, expected):
    assert calculate_delivery(weight, distance, kind, vip) == expected


@pytest.mark.parametrize(
    "weight,distance,kind",
    [
        (0, 10, "1"),
        (-1, 10, "1"),
        (5, 0, "1"),
        (5, -1, "1"),
        (5, 10, "9"),
    ],
)
def test_invalid_delivery(weight, distance, kind):
    with pytest.raises(ValueError):
        calculate_delivery(weight, distance, kind)
