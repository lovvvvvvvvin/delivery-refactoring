import json
import os
import math


orders = []


def delivery(history=[]):
    print("=== Сервис доставки ===")

    name = input("Имя клиента: ")

    try:
        weight = float(input("Вес посылки (кг): "))
        distance = float(input("Расстояние (км): "))
    except:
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
    vip = input("VIP клиент? (y/n): ")

    if kind == "1":
        price = 500 + weight * 100 + distance * 20
        if vip == "y":
            price = price - price * 0.1
        if weight > 20:
            price = price + 1000
        status = "standard"

    elif kind == "2":
        price = 1000 + weight * 150 + distance * 40
        if vip == "y":
            price = price - price * 0.1
        if weight > 20:
            price = price + 1000
        status = "express"

    elif kind == "3":
        price = 3000 + weight * 300 + distance * 60
        if vip == "y":
            price = price - price * 0.1
        if weight > 20:
            price = price + 1000
        status = "international"

    elif kind == "4":
        price = 200 + weight * 50
        if vip == "y":
            price = price - price * 0.1
        if weight > 20:
            price = price + 1000
        status = "pickup"

    else:
        print("Неизвестный тип доставки")
        return

    price = round(price, 2)

    order = {
        "name": name,
        "weight": weight,
        "distance": distance,
        "type": status,
        "vip": vip == "y",
        "price": price
    }

    history.append(order)
    orders.append(order)

    try:
        f = open("orders.json", "r", encoding="utf-8")
        data = json.load(f)
        f.close()
    except:
        data = []

    data.append(order)

    f = open("orders.json", "w", encoding="utf-8")
    json.dump(data, f, ensure_ascii=False, indent=4)
    f.close()

    print("Клиент: %s" % name)
    print("Тип доставки: %s" % status)
    print("Стоимость: %.2f тг" % price)
    print("Заказ сохранен")


if __name__ == "__main__":
    delivery()
