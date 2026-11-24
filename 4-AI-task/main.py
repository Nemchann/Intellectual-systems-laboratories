
from inference import (
    load_knowledge_base,
    run_expert_system
)

from explanations import (
    load_explanations,
    explain_result
)

from console_interface import (
    load_questions,
    collect_answers
)


def main():

    # Загружаем базу знаний.
    knowledge_base = load_knowledge_base()

    plants = knowledge_base["plants"]
    compatibility = knowledge_base["compatibility"]
    graph = knowledge_base["graph"]

    # Загружаем объяснения и вопросы.
    explanations = load_explanations()
    questions = load_questions()

    # Проводим опрос пользователя.
    answers = collect_answers(questions)

    # Запускаем экспертную систему.
    results = run_expert_system(
        answers=answers,
        plants=plants,
        compatibility=compatibility,
        graph=graph
    )

    # Выводим результаты и объяснения.
    print("\n" + "=" * 72)
    print("РЕЗУЛЬТАТЫ ПОДБОРА")
    print("=" * 72)

    for position, result in enumerate(results, start=1):

        explanation = explain_result(
            result,
            explanations,
            answers
        )

        print("\n" + "-" * 72)

        print(
            f"{position}. {explanation['name']}"
        )

        print(
            f"Итоговая совместимость: "
            f"{explanation['final_percentage']}%"
        )

        print(
            f"Уровень: "
            f"{explanation['final_level_label']}"
        )

        print("\nОбъяснение по критериям:")

        for item in explanation["criteria"]:

            print(
                f"\n{item['name']}: "
                f"{item['value']:.2f}"
            )

            print(f"  {item['description']}")

        print("\nОбобщённые критерии:")

        for item in explanation["groups"]:

            print(
                f"\n{item['name']}: "
                f"{item['value']:.2f}"
            )

            print(f"  {item['description']}")

    print("\n" + "=" * 72)
    print("Подбор завершён!")


if __name__ == "__main__":
    main()
