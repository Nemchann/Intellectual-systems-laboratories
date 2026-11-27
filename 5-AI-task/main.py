from membership import (
    load_expert_data,
    calculate_average_memberships,
    calculate_input_memberships
)
from membership import output_memberships

# Загружаем оценки экспертов
lighting_data = load_expert_data("data/experts_lighting.json")

# Рассчитываем усреднённые функции
lighting_averages = calculate_average_memberships(lighting_data)

# Проверяем значение X = 0.25
lighting_result = calculate_input_memberships(
    0.25,
    lighting_data["points"],
    lighting_averages
)

print(lighting_result)
print(output_memberships(0.4))