
import json
from pathlib import Path

import numpy as np


TERMS = ("low", "medium", "high")


def load_expert_data(file_path):
    """
    Загружает бинарные оценки экспертов из JSON-файла.
    """
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    validate_expert_data(data)

    return data


def validate_expert_data(data):
    """
    Проверяет корректность структуры и значений JSON-файла.
    """
    if "points" not in data or "experts" not in data:
        raise ValueError("В JSON отсутствуют points или experts.")

    points = data["points"]
    experts = data["experts"]

    if not experts:
        raise ValueError("Список экспертов не должен быть пустым.")

    if len(points) < 2:
        raise ValueError("Необходимо задать минимум две точки шкалы.")

    if any(not 0 <= point <= 1 for point in points):
        raise ValueError("Точки шкалы должны находиться в диапазоне [0; 1].")

    if any(points[i] >= points[i + 1] for i in range(len(points) - 1)):
        raise ValueError("Точки шкалы должны строго возрастать.")

    for expert in experts:
        if "ratings" not in expert:
            raise ValueError(f"У эксперта {expert.get('id', '?')} отсутствует ratings.")

        ratings = expert["ratings"]

        for term in TERMS:
            if term not in ratings:
                raise ValueError(f"У эксперта отсутствует терм {term}.")

            values = ratings[term]

            if len(values) != len(points):
                raise ValueError(
                    f"Количество оценок терма {term} "
                    f"не совпадает с количеством точек шкалы."
                )

            if any(value not in (0, 1) for value in values):
                raise ValueError(
                    f"Оценки терма {term} должны быть только 0 или 1."
                )


def calculate_average_memberships(data):
    """
    Рассчитывает усреднённые функции принадлежности
    на основе оценок всех экспертов.

    Возвращает словарь:
    {
        "low": [...],
        "medium": [...],
        "high": [...]
    }
    """
    experts = data["experts"]
    expert_count = len(experts)

    averages = {}

    for term in TERMS:
        ratings = [
            expert["ratings"][term]
            for expert in experts
        ]

        averages[term] = (
            np.sum(ratings, axis=0) / expert_count
        ).tolist()

    return averages


def piecewise_linear_membership(value, points, membership_values):
    """
    Вычисляет степень принадлежности методом
    кусочно-линейной интерполяции.

    value — входное значение;
    points — точки шкалы;
    membership_values — значения функции в этих точках.
    """
    if not 0 <= value <= 1:
        raise ValueError("Входное значение должно быть в диапазоне [0; 1].")

    return float(np.interp(value, points, membership_values))


def calculate_input_memberships(value, points, averages):
    """
    Вычисляет степени принадлежности входного значения
    всем трём термам: low, medium, high.
    """
    return {
        term: piecewise_linear_membership(
            value,
            points,
            averages[term]
        )
        for term in TERMS
    }


def output_memberships(value):
    """
    Функции принадлежности выходной переменной Z.

    low    — трапециевидная;
    medium — треугольная;
    high   — трапециевидная.
    """
    if not 0 <= value <= 1:
        raise ValueError("Выходное значение должно быть в диапазоне [0; 1].")

    # Низкое соответствие: (0, 0, 0.25, 0.5)
    if value <= 0.25:
        low = 1.0
    elif value < 0.5:
        low = (0.5 - value) / 0.25
    else:
        low = 0.0

    # Среднее соответствие: (0.25, 0.5, 0.75)
    if value <= 0.25 or value >= 0.75:
        medium = 0.0
    elif value <= 0.5:
        medium = (value - 0.25) / 0.25
    else:
        medium = (0.75 - value) / 0.25

    # Высокое соответствие: (0.5, 0.75, 1, 1)
    if value <= 0.5:
        high = 0.0
    elif value < 0.75:
        high = (value - 0.5) / 0.25
    else:
        high = 1.0

    return {
        "low": low,
        "medium": medium,
        "high": high
    }
