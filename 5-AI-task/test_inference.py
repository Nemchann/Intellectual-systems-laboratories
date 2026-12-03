
from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships
)

from inference import run_inference


# Загружаем экспертные оценки
lighting_data = load_expert_data("data/experts_lighting.json")
watering_data = load_expert_data("data/experts_watering.json")

# Рассчитываем усреднённые функции принадлежности
lighting_averages = calculate_average_memberships(lighting_data)
watering_averages = calculate_average_memberships(watering_data)

# Задаём тестовые значения входных переменных
x = 0.25
y = 0.65

# Фаззификация входных значений
lighting_memberships = calculate_input_memberships(
    x,
    lighting_data["points"],
    lighting_averages
)

watering_memberships = calculate_input_memberships(
    y,
    watering_data["points"],
    watering_averages
)

print("Входные значения:")
print(f"Освещение X = {x}")
print(f"Полив Y = {y}")

print("\nСтепени принадлежности X:")
for term, value in lighting_memberships.items():
    print(f"{term}: {value:.2f}")

print("\nСтепени принадлежности Y:")
for term, value in watering_memberships.items():
    print(f"{term}: {value:.2f}")

# Выполняем нечёткий вывод Мамдани
result = run_inference(
    lighting_memberships,
    watering_memberships
)

print("\nАктивация правил:")
for rule in result["activations"]:
    print(
        f"Правило {rule['id']}: "
        f"{rule['lighting']} AND {rule['watering']} "
        f"-> {rule['result']}, "
        f"alpha = {rule['activation']:.2f}"
    )

print("\nИтоговый результат:")
print(f"Z* = {result['value']:.4f}")

print("\nПринадлежность результата выходным термам:")
for term, value in result["result_memberships"].items():
    print(f"{term}: {value:.4f}")

# Определяем словесную интерпретацию результата
best_term = max(
    result["result_memberships"],
    key=result["result_memberships"].get
)

interpretations = {
    "low": "Низкое соответствие",
    "medium": "Среднее соответствие",
    "high": "Высокое соответствие"
}

print(f"\nИнтерпретация: {interpretations[best_term]}")

# zero_memberships = {
#     "low": 0.0,
#     "medium": 0.0,
#     "high": 0.0
# }
#
# result = run_inference(
#     zero_memberships,
#     zero_memberships
# )