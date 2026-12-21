"""Расчётная проверка проекта. Запуск командой python3 check.py."""
from decimal import Decimal as D


def check(cpu, gpu, other, rate, free):
    load = cpu + gpu + other
    required = D(rate) * 7200 / 8000 * D("1.2")
    return load, 520 - load, required, load <= 520 and free >= required


cases = [
    ("Базовый", 181, 200, 50, 50, 54, True),
    ("Ещё 30 Вт", 181, 200, 80, 50, 54, True),
    ("Порог", 181, 289, 50, 50, 54, True),
    ("Превышение", 181, 290, 50, 50, 54, False),
    ("Поток 80 Мбит/с", 181, 200, 50, 80, 54, False),
    ("Свободно 90 ГБ", 181, 200, 50, 80, 90, True),
]
for name, *parameters, expected in cases:
    power, margin, storage, ok = check(*parameters)
    assert ok == expected, name
    print(f"{name} | {power} Вт | {margin:+} Вт | {storage:.1f} ГБ | {'проходит' if ok else 'отказ'}")
