import json

import pytest

import delivery


@pytest.mark.parametrize(
    "weight,distance,kind,vip,expected",
    [
        (5, 10, "1", "n", 1200),
        (5, 10, "1", "y", 1080),
        (5, 10, "2", "n", 2150),
        (5, 10, "3", "n", 5100),
        (5, 10, "4", "n", 450),
        (20, 10, "1", "n", 2700),
        (21, 10, "1", "n", 3800),
        (0.5, 1, "1", "n", 570),
    ],
)
def test_delivery_price(
    monkeypatch, tmp_path, weight, distance, kind, vip, expected
):
    monkeypatch.chdir(tmp_path)
    answers = iter(["Alex", str(weight), str(distance), kind, vip])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    delivery.delivery()

    data = json.loads((tmp_path / "orders.json").read_text())
    assert data[0]["price"] == expected


@pytest.mark.parametrize(
    "answers,message",
    [
        (["Alex", "0", "10"], "Некорректный вес"),
        (["Alex", "5", "-1"], "Некорректное расстояние"),
        (["Alex", "abc"], "Ошибка ввода"),
        (["Alex", "5", "10", "9", "n"], "Неизвестный тип доставки"),
    ],
)
def test_invalid_input(monkeypatch, tmp_path, capsys, answers, message):
    monkeypatch.chdir(tmp_path)
    values = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(values))

    delivery.delivery()

    assert message in capsys.readouterr().out
    assert not (tmp_path / "orders.json").exists()
