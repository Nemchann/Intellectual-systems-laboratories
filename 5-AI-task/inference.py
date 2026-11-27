
import numpy as np

from membership import output_memberships
from rules import RULES, calculate_rule_activations, validate_rules


def aggregate_output(activations, z_values):
    """
    Выполняет импликацию и агрегирование выходных функций.

    1. Обрезает функцию принадлежности каждого выходного терма
       на уровне активации соответствующего правила.
    2. Объединяет результаты операцией максимума.

    Возвращает агрегированную функцию и функции по термам.
    """
    terms = ("low", "medium", "high")

    # Для каждого выходного терма храним результирующую функцию
    aggregated_terms = {
        term: np.zeros_like(z_values, dtype=float)
        for term in terms
    }

    for rule in activations:
        term = rule["result"]
        alpha = rule["activation"]

        # Строим выходную функцию принадлежности
        membership_values = np.array([
            output_memberships(z)["low"] if term == "low"
            else output_memberships(z)["medium"] if term == "medium"
            else output_memberships(z)["high"]
            for z in z_values
        ])

        # Импликация: обрезание функции по уровню alpha
        clipped = np.minimum(alpha, membership_values)

        # Если несколько правил дают один терм,
        # объединяем их результаты операцией максимума
        aggregated_terms[term] = np.maximum(
            aggregated_terms[term],
            clipped
        )

    # Агрегирование всех выходных термов
    aggregated = np.maximum.reduce([
        aggregated_terms[term]
        for term in terms
    ])

    return aggregated, aggregated_terms


def defuzzify(z_values, aggregated):
    """
    Выполняет дефаззификацию методом центра тяжести.

    Возвращает чёткое значение Z.
    """
    # Площадь под агрегированной функцией
    area = np.trapezoid(aggregated, z_values)

    if area == 0:
        raise ValueError(
            "Нет активных правил: агрегированная функция имеет нулевую площадь."
        )

    # Первый момент площади относительно начала координат
    moment = np.trapezoid(
        z_values * aggregated,
        z_values
    )

    return float(moment / area)


def run_inference(lighting_memberships,
                  watering_memberships,
                  rules=RULES,
                  resolution=1001):
    """
    Выполняет полный нечёткий вывод Мамдани.

    lighting_memberships — степени принадлежности освещения X;
    watering_memberships — степени принадлежности полива Y;
    rules — база нечётких правил;
    resolution — количество точек для численного интегрирования.

    Возвращает словарь с результатами всех этапов.
    """
    validate_rules(rules)

    if resolution < 2:
        raise ValueError("Разрешение должно быть не меньше двух точек.")

    # Проверяем входные степени принадлежности
    for memberships in (lighting_memberships, watering_memberships):
        for term in ("low", "medium", "high"):
            if term not in memberships:
                raise ValueError(f"Отсутствует степень принадлежности {term}.")

            value = memberships[term]

            if not 0 <= value <= 1:
                raise ValueError(
                    "Степени принадлежности должны находиться в диапазоне [0; 1]."
                )

    # Этап 1 и 2: расчёт активации правил
    activations = calculate_rule_activations(
        lighting_memberships,
        watering_memberships,
        rules
    )

    # Создаём сетку выходной переменной Z
    z_values = np.linspace(0, 1, resolution)

    # Этап 3: импликация и агрегирование
    aggregated, aggregated_terms = aggregate_output(
        activations,
        z_values
    )

    # Этап 4: дефаззификация
    crisp_value = defuzzify(
        z_values,
        aggregated
    )

    # Степени принадлежности полученного чёткого значения
    result_memberships = output_memberships(crisp_value)

    return {
        "value": crisp_value,
        "activations": activations,
        "z_values": z_values,
        "aggregated": aggregated,
        "aggregated_terms": aggregated_terms,
        "result_memberships": result_memberships
    }
