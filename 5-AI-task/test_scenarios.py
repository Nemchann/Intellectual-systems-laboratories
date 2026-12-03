
from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships
)
from inference import run_inference
from scenarios import SCENARIOS, INTERPRETATIONS


# Загружаем экспертные данные
lighting_data = load_expert_data("data/experts_lighting.json")
watering_data = load_expert_data("data/experts_watering.json")

# Вычисляем усреднённые функции принадлежности
lighting_averages = calculate_average_memberships(lighting_data)
watering_averages = calculate_average_memberships(watering_data)


for scenario in SCENARIOS:
    x = scenario["lighting"]
    y = scenario["watering"]

    lighting_memberships = calculate_input_memberships(
        x, lighting_data["points"], lighting_averages
    )
    watering_memberships = calculate_input_memberships(
        y, watering_data["points"], watering_averages
    )

    result = run_inference(
        lighting_memberships,
        watering_memberships
    )

    best_term = max(
        result["result_memberships"],
        key=result["result_memberships"].get
    )

    print("\n" + "=" * 50)
    print(f"Сценарий {scenario['id']}: {scenario['name']}")
    print("=" * 50)

    print(f"Освещение X = {x}")
    print(f"Полив Y = {y}")

    print("\nСтепени принадлежности освещения:")
    for term, value in lighting_memberships.items():
        print(f"{INTERPRETATIONS[term]}: {value:.2f}")

    print("\nСтепени принадлежности полива:")
    for term, value in watering_memberships.items():
        print(f"{INTERPRETATIONS[term]}: {value:.2f}")

    print("\nАктивация правил:")
    for rule in result["activations"]:
        if rule["activation"] > 0:
            print(
                f"Правило {rule['id']}: "
                f"{rule['lighting']} AND {rule['watering']} "
                f"-> {rule['result']}, "
                f"alpha = {rule['activation']:.2f}"
            )

    print(f"\nИтоговое значение Z* = {result['value']:.4f}")

    print("\nПринадлежность результата выходным термам:")
    for term, value in result["result_memberships"].items():
        print(f"{INTERPRETATIONS[term]}: {value:.4f}")

    print(f"\nФактическая интерпретация: {INTERPRETATIONS[best_term]}")
    print(f"Ожидаемая интерпретация: {INTERPRETATIONS[scenario['expected']]}")

    if best_term == scenario["expected"]:
        print("Проверка сценария: успешно")
    else:
        print("Проверка сценария: результат отличается от ожидания")
