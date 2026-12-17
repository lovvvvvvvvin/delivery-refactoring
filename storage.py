import json
from dataclasses import asdict
from pathlib import Path

from models import Order


def save_order(
    order: Order,
    path: Path = Path("orders.json"),
) -> None:
    try:
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        data = []

    data.append(asdict(order))

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
