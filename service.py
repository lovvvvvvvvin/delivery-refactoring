from constants import (
    HEAVY_WEIGHT_FEE,
    HEAVY_WEIGHT_LIMIT,
    TARIFFS,
    VIP_DISCOUNT,
)


def calculate_delivery(
    weight: float,
    distance: float,
    kind: str,
    vip: bool = False,
) -> tuple[float, str]:
    if weight <= 0:
        raise ValueError("Некорректный вес")

    if distance <= 0:
        raise ValueError("Некорректное расстояние")

    if kind not in TARIFFS:
        raise ValueError("Неизвестный тип доставки")

    base, weight_rate, distance_rate, status = TARIFFS[kind]

    price = base + weight * weight_rate + distance * distance_rate

    if vip:
        price -= price * VIP_DISCOUNT

    if weight > HEAVY_WEIGHT_LIMIT:
        price += HEAVY_WEIGHT_FEE

    return round(price, 2), status
