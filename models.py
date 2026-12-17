from dataclasses import dataclass


@dataclass
class Order:
    name: str
    weight: float
    distance: float
    type: str
    vip: bool
    price: float
