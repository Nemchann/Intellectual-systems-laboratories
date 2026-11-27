
from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships
)
from inference import run_inference

from visualization import (
    plot_input_memberships,
    plot_output_memberships,
    plot_inference_result
)


# Загрузка экспертных оценок
lighting_data = load_expert_data("data/experts_lighting.json")
watering_data = load_expert_data("data/experts_watering.json")

# Усреднение оценок экспертов
lighting_averages = calculate_average_memberships(lighting_data)
watering_averages = calculate_average_memberships(watering_data)

# График функций принадлежности освещения
plot_input_memberships(
    lighting_data["points"],
    lighting_averages,
    "Функции принадлежности освещения",
    "Степень соответствия освещения"
)

# График функций принадлежности полива
plot_input_memberships(
    watering_data["points"],
    watering_averages,
    "Функции принадлежности полива",
    "Степень соответствия полива"
)

# График выходных функций принадлежности
plot_output_memberships()


# Тестовый сценарий
x = 0.25
y = 0.65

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

# График результата нечёткого вывода
plot_inference_result(
    result,
    title=f"Результат вывода: X = {x}, Y = {y}"
)
