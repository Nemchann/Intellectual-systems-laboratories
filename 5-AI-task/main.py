
from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships
)

from inference import run_inference

from scenarios import SCENARIOS, INTERPRETATIONS

from visualization import (
    plot_input_memberships,
    plot_output_memberships,
    plot_inference_result
)


# Настройка отображения графиков
SHOW_GRAPHS = True


def print_scenario_result(scenario, result,
                          lighting_memberships,
                          watering_memberships):
    """
    Выводит подробные результаты одного сценария.
    """

    print("\n" + "=" * 55)
    print(f"СЦЕНАРИЙ {scenario['id']}: {scenario['name']}")
    print("=" * 55)

    print(f"Освещение X = {scenario['lighting']}")
    print(f"Полив Y = {scenario['watering']}")

    print("\nСтепени принадлежности освещения:")
    for term, value in lighting_memberships.items():
        print(f"{INTERPRETATIONS[term]}: {value:.4f}")

    print("\nСтепени принадлежности полива:")
    for term, value in watering_memberships.items():
        print(f"{INTERPRETATIONS[term]}: {value:.4f}")

    print("\nАктивация правил:")
    for rule in result["activations"]:
        if rule["activation"] > 0:
            print(
                f"Правило {rule['id']}: "
                f"{rule['lighting']} AND {rule['watering']} "
                f"-> {rule['result']}, "
                f"alpha = {rule['activation']:.4f}"
            )

    print(f"\nИтоговое значение Z* = {result['value']:.4f}")

    print("\nСтепени принадлежности выходным термам:")
    for term, value in result["result_memberships"].items():
        print(f"{INTERPRETATIONS[term]}: {value:.4f}")

    best_term = max(
        result["result_memberships"],
        key=result["result_memberships"].get
    )

    print(f"\nИнтерпретация: {INTERPRETATIONS[best_term]}")
    print(
        f"Ожидаемый результат: "
        f"{INTERPRETATIONS[scenario['expected']]}"
    )

    if best_term == scenario["expected"]:
        print("Проверка сценария: успешно")
    else:
        print("Проверка сценария: результат отличается от ожидания")


def main():
    """
    Основная функция программы.
    """

    print("СИСТЕМА НЕЧЁТКОГО ВЫВОДА")
    print("Предметная область: подбор комнатных растений")

    # 1. Загрузка экспертных данных
    lighting_data = load_expert_data(
        "data/experts_lighting.json"
    )

    watering_data = load_expert_data(
        "data/experts_watering.json"
    )

    # 2. Усреднение экспертных оценок
    lighting_averages = calculate_average_memberships(
        lighting_data
    )

    watering_averages = calculate_average_memberships(
        watering_data
    )

    # 3. Построение графиков входных и выходной переменных
    if SHOW_GRAPHS:
        plot_input_memberships(
            lighting_data["points"],
            lighting_averages,
            "Функции принадлежности освещения",
            "Степень соответствия освещения"
        )

        plot_input_memberships(
            watering_data["points"],
            watering_averages,
            "Функции принадлежности полива",
            "Степень соответствия полива"
        )

        plot_output_memberships()

    # 4. Выполнение трёх сценариев
    for scenario in SCENARIOS:

        x = scenario["lighting"]
        y = scenario["watering"]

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

        # Нечёткий вывод Мамдани
        result = run_inference(
            lighting_memberships,
            watering_memberships
        )

        # Вывод результатов
        print_scenario_result(
            scenario,
            result,
            lighting_memberships,
            watering_memberships
        )

        # Визуализация результата
        if SHOW_GRAPHS:
            plot_inference_result(
                result,
                title=(
                    f"Сценарий {scenario['id']}: "
                    f"{scenario['name']}"
                )
            )

    print("\n" + "=" * 55)
    print("Выполнение программы завершено.")
    print("=" * 55)


if __name__ == "__main__":
    main()
