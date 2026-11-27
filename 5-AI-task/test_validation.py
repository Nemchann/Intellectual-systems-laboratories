
from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships,
    output_memberships,
    piecewise_linear_membership
)
import numpy as np
from rules import RULES, validate_rules
from inference import run_inference

lighting_data = load_expert_data("data/experts_lighting.json")
watering_data = load_expert_data("data/experts_watering.json")

lighting_averages = calculate_average_memberships(lighting_data)
watering_averages = calculate_average_memberships(watering_data)

boundary_values = [0.0, 0.1, 0.9, 1.0]

print("ПРОВЕРКА ГРАНИЦ ВХОДНЫХ ПЕРЕМЕННЫХ")

for value in boundary_values:
    lighting = calculate_input_memberships(
        value, lighting_data["points"], lighting_averages
    )

    watering = calculate_input_memberships(
        value, watering_data["points"], watering_averages
    )

    print(f"\nВходное значение: {value}")
    print("Освещение:", lighting)
    print("Полив:", watering)


print("\nПРОВЕРКА ЗНАЧЕНИЙ ЗА ПРЕДЕЛАМИ ДИАПАЗОНА")

for value in [-0.1, 1.1]:
    try:
        calculate_input_memberships(
            value, lighting_data["points"], lighting_averages
        )
        print(f"Ошибка: значение {value} не было отклонено.")
    except ValueError as error:
        print(f"Значение {value} отклонено: {error}")


print("\nПРОВЕРКА ФУНКЦИЙ ПРИНАДЛЕЖНОСТИ")

test_points = np.linspace(0, 1, 101)

for variable_name, points, averages in [
    ("Освещение", lighting_data["points"], lighting_averages),
    ("Полив", watering_data["points"], watering_averages)
]:
    for value in test_points:
        memberships = calculate_input_memberships(
            value, points, averages
        )

        for term, degree in memberships.items():
            assert 0.0 <= degree <= 1.0, (
                f"{variable_name}: неверная степень принадлежности "
                f"{term} в точке {value}"
            )

        assert any(degree > 0 for degree in memberships.values()), (
            f"{variable_name}: нет активных термов в точке {value}"
        )

    print(f"{variable_name}: проверка пройдена")

# Проверяем выходные функции принадлежности
for value in test_points:
    memberships = output_memberships(value)

    for term, degree in memberships.items():
        assert 0.0 <= degree <= 1.0

    assert any(degree > 0 for degree in memberships.values())

print("Выходная переменная Z: проверка пройдена")


print("\nПРОВЕРКА БАЗЫ ПРАВИЛ")

validate_rules(RULES)

print("База правил содержит все 9 уникальных сочетаний.")


print("\nПРОВЕРКА ОТСУТСТВИЯ АКТИВНЫХ ПРАВИЛ")

zero_memberships = {
    "low": 0.0,
    "medium": 0.0,
    "high": 0.0
}

try:
    run_inference(zero_memberships, zero_memberships)
    print("Ошибка: система не обнаружила отсутствие активных правил.")

except ValueError as error:
    print("Отсутствие активных правил обработано корректно.")
    print("Сообщение:", error)

print("\n")
# Проверка некорректных данных

valid_memberships = {
    "low": 0.5,
    "medium": 0.5,
    "high": 0.0
}

# 1. Отсутствует терм
try:
    invalid = {"low": 0.5, "medium": 0.5}
    run_inference(invalid, valid_memberships)
    print("Ошибка: отсутствие терма не обнаружено.")

except ValueError as error:
    print("Отсутствующий терм обнаружен:", error)


# 2. Степень принадлежности вне диапазона
try:
    invalid = {
        "low": 1.2,
        "medium": 0.5,
        "high": 0.0
    }
    run_inference(invalid, valid_memberships)
    print("Ошибка: неверная степень принадлежности не обнаружена.")

except ValueError as error:
    print("Неверная степень принадлежности обнаружена:", error)


# 3. Недопустимое разрешение
try:
    run_inference(
        valid_memberships,
        valid_memberships,
        resolution=1
    )
    print("Ошибка: неверное разрешение не обнаружено.")

except ValueError as error:
    print("Недопустимое разрешение обнаружено:", error)


# 4. Выходное значение за пределами диапазона
try:
    output_memberships(1.2)
    print("Ошибка: неверное выходное значение не обнаружено.")

except ValueError as error:
    print("Выходное значение отклонено:", error)
