
import numpy as np
import matplotlib.pyplot as plt

from membership import output_memberships


TERMS = ("low", "medium", "high")

TERM_NAMES = {
    "low": "Низкое",
    "medium": "Среднее",
    "high": "Высокое"
}


def plot_input_memberships(points, averages, title, xlabel):
    """
    Строит функции принадлежности входной переменной
    на основе усреднённых оценок экспертов.
    """
    plt.figure(figsize=(9, 5))

    for term in TERMS:
        plt.plot(
            points,
            averages[term],
            marker="o",
            label=TERM_NAMES[term]
        )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Степень принадлежности")
    plt.xlim(0, 1)
    plt.ylim(0, 1.05)
    plt.xticks(np.arange(0, 1.01, 0.1))
    plt.yticks(np.arange(0, 1.01, 0.1))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_output_memberships():
    """
    Строит функции принадлежности выходной переменной Z.
    """
    z_values = np.linspace(0, 1, 1001)

    memberships = {
        term: [output_memberships(z)[term] for z in z_values]
        for term in TERMS
    }

    plt.figure(figsize=(9, 5))

    for term in TERMS:
        plt.plot(
            z_values,
            memberships[term],
            label=TERM_NAMES[term]
        )

    plt.title("Функции принадлежности выходной переменной Z")
    plt.xlabel("Степень соответствия Z")
    plt.ylabel("Степень принадлежности")
    plt.xlim(0, 1)
    plt.ylim(0, 1.05)
    plt.xticks(np.arange(0, 1.01, 0.1))
    plt.yticks(np.arange(0, 1.01, 0.1))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_inference_result(result, title="Результат нечёткого вывода"):
    """
    Строит агрегированную выходную функцию
    и отмечает результат дефаззификации Z*.
    """
    z_values = result["z_values"]
    aggregated = result["aggregated"]
    crisp_value = result["value"]

    plt.figure(figsize=(9, 5))

    # Агрегированная функция
    plt.plot(
        z_values,
        aggregated,
        label="Агрегированная функция",
        linewidth=2
    )

    # Отдельные выходные термы после импликации
    for term in TERMS:
        plt.plot(
            z_values,
            result["aggregated_terms"][term],
            linestyle="--",
            label=f"Обрезанный терм: {TERM_NAMES[term]}"
        )

    # Центр тяжести
    plt.axvline(
        crisp_value,
        linestyle=":",
        linewidth=2,
        label=f"Z* = {crisp_value:.4f}"
    )

    plt.title(title)
    plt.xlabel("Степень соответствия Z")
    plt.ylabel("Степень принадлежности")
    plt.xlim(0, 1)
    plt.ylim(0, 1.05)
    plt.xticks(np.arange(0, 1.01, 0.1))
    plt.yticks(np.arange(0, 1.01, 0.1))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
