
TERMS = ("low", "medium", "high")


# База из девяти нечётких правил
RULES = [
    {
        "id": 1,
        "lighting": "low",
        "watering": "low",
        "result": "low"
    },
    {
        "id": 2,
        "lighting": "low",
        "watering": "medium",
        "result": "low"
    },
    {
        "id": 3,
        "lighting": "low",
        "watering": "high",
        "result": "low"
    },
    {
        "id": 4,
        "lighting": "medium",
        "watering": "low",
        "result": "low"
    },
    {
        "id": 5,
        "lighting": "medium",
        "watering": "medium",
        "result": "medium"
    },
    {
        "id": 6,
        "lighting": "medium",
        "watering": "high",
        "result": "medium"
    },
    {
        "id": 7,
        "lighting": "high",
        "watering": "low",
        "result": "low"
    },
    {
        "id": 8,
        "lighting": "high",
        "watering": "medium",
        "result": "medium"
    },
    {
        "id": 9,
        "lighting": "high",
        "watering": "high",
        "result": "high"
    }
]


def validate_rules(rules=RULES):
    """
    Проверяет корректность базы нечётких правил.
    """
    expected_combinations = {
        (lighting, watering)
        for lighting in TERMS
        for watering in TERMS
    }

    actual_combinations = set()

    for rule in rules:
        lighting = rule["lighting"]
        watering = rule["watering"]
        result = rule["result"]

        if lighting not in TERMS:
            raise ValueError(
                f"Некорректный терм освещения в правиле {rule['id']}."
            )

        if watering not in TERMS:
            raise ValueError(
                f"Некорректный терм полива в правиле {rule['id']}."
            )

        if result not in TERMS:
            raise ValueError(
                f"Некорректный выходной терм в правиле {rule['id']}."
            )

        combination = (lighting, watering)

        if combination in actual_combinations:
            raise ValueError(
                f"Повторяется комбинация в правиле {rule['id']}."
            )

        actual_combinations.add(combination)

    missing = expected_combinations - actual_combinations

    if missing:
        raise ValueError(
            f"В базе правил отсутствуют комбинации: {missing}"
        )

    return True


def calculate_rule_activations(lighting_memberships,
                               watering_memberships,
                               rules=RULES):
    """
    Рассчитывает степень активации каждого правила
    методом Мамдани (операция И = минимум).

    lighting_memberships — степени принадлежности X;
    watering_memberships — степени принадлежности Y.

    Возвращает список активированных правил
    с рассчитанными степенями активации.
    """
    activations = []

    for rule in rules:
        lighting_value = lighting_memberships[rule["lighting"]]
        watering_value = watering_memberships[rule["watering"]]

        # Операция И: минимум двух степеней принадлежности
        alpha = min(lighting_value, watering_value)

        activations.append({
            "id": rule["id"],
            "lighting": rule["lighting"],
            "watering": rule["watering"],
            "result": rule["result"],
            "activation": alpha
        })

    return activations


if __name__ == "__main__":
    print("Проверка базы правил:")

    if validate_rules():
        print("База правил корректна.")
        print(f"Количество правил: {len(RULES)}")