from models import Order
from service import calculate_delivery
from storage import save_order


def delivery() -> None:
    print("=== Сервис доставки ===")
    name = input("Имя клиента: ")

    try:
        weight = float(input("Вес посылки (кг): "))
        distance = float(input("Расстояние (км): "))
    except ValueError:
        print("Ошибка ввода")
        return

    if weight <= 0:
        print("Некорректный вес")
        return

    if distance <= 0:
        print("Некорректное расстояние")
        return

    print("1 - Обычная доставка")
    print("2 - Экспресс доставка")
    print("3 - Международная доставка")
    print("4 - Самовывоз")

    kind = input("Тип доставки: ")
    vip = input("VIP клиент? (y/n): ") == "y"

    try:
        price, status = calculate_delivery(weight, distance, kind, vip)
    except ValueError as error:
        print(error)
        return

    order = Order(name, weight, distance, status, vip, price)
    save_order(order)

    print(f"Клиент: {name}")
    print(f"Тип доставки: {status}")
    print(f"Стоимость: {price:.2f} тг")
    print("Заказ сохранен")


if __name__ == "__main__":
    delivery()
