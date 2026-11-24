
import json
from pathlib import Path


def load_questions(filename="questions.json"):
    """Загрузка вопросов из JSON-файла."""

    project_dir = Path(__file__).resolve().parent

    possible_paths = [
        project_dir / "data" / filename,
        project_dir / filename
    ]

    for file_path in possible_paths:
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            return data["questions"]

    raise FileNotFoundError(
        f"Файл {filename} не найден."
    )


def ask_single_choice(question):
    """Обработка вопроса с одиночным выбором."""

    options = question["options"]

    while True:
        print("\n" + question["text"])

        for index, option in enumerate(options, start=1):
            print(f"{index}. {option['label']}")

        choice = input("\nВаш ответ: ").strip()

        if choice.isdigit():
            choice_number = int(choice)

            if 1 <= choice_number <= len(options):
                return options[choice_number - 1]["value"]

        print(
            f"Введите число от 1 до {len(options)}."
        )


def ask_multiple_choice(question):
    """Обработка вопроса с множественным выбором."""

    options = question["options"]

    while True:
        print("\n" + question["text"])

        for index, option in enumerate(options, start=1):
            print(f"{index}. {option['label']}")

        print(
            "\nМожно выбрать несколько вариантов "
            "(например: 1, 2)."
        )

        choice = input("Ваш ответ: ").strip()

        try:
            # Поддерживаем ввод через запятую или пробел.
            numbers = [
                int(item)
                for item in choice.replace(",", " ").split()
            ]

            if not numbers:
                raise ValueError

            if any(
                number < 1 or number > len(options)
                for number in numbers
            ):
                raise ValueError

            # Убираем повторяющиеся номера,
            # сохраняя порядок выбора.
            numbers = list(dict.fromkeys(numbers))

            return [
                options[number - 1]["value"]
                for number in numbers
            ]

        except ValueError:
            print(
                "Некорректный ввод. "
                "Выберите номера вариантов из списка."
            )


def ask_question(question):
    """Определение способа обработки вопроса."""

    question_type = question["type"]

    if question_type in ("single_choice", "care_difficulty"):
        return ask_single_choice(question)

    if question_type == "multiple_choice":
        return ask_multiple_choice(question)

    raise ValueError(
        f"Неизвестный тип вопроса: {question_type}"
    )


def collect_answers(questions):
    """Проведение опроса и формирование ответов."""

    answers = {}

    print("=" * 72)
    print("ЭКСПЕРТНАЯ СИСТЕМА ПОДБОРА КОМНАТНЫХ РАСТЕНИЙ")
    print("=" * 72)

    print(
        "\nОтветьте на вопросы, чтобы получить "
        "подходящие варианты комнатных растений."
    )

    for question in questions:

        field = question["field"]

        # Q9 задаётся только при наличии животных.
        if (
            field == "pet_risks"
            and answers.get("any_pet") == "no"
        ):
            continue

        answer = ask_question(question)

        answers[field] = answer

    print("\nОпрос завершён!")

    return answers
