from rules import validate_rules, RULES, calculate_rule_activations

if __name__ == "__main__":
    print("Проверка базы правил:")

    if validate_rules():
        print("База правил корректна.")
        print(f"Количество правил: {len(RULES)}")

    # Условные степени принадлежности для X и Y
    lighting = {
        "low": 0.2,
        "medium": 0.8,
        "high": 0.0
    }

    watering = {
        "low": 0.0,
        "medium": 0.6,
        "high": 0.4
    }

    activations = calculate_rule_activations(
        lighting,
        watering
    )

    print("\nАктивация правил:")

    for rule in activations:
        print(
            f"Правило {rule['id']}: "
            f"X={rule['lighting']}, "
            f"Y={rule['watering']}, "
            f"Z={rule['result']}, "
            f"α={rule['activation']:.2f}"
        )