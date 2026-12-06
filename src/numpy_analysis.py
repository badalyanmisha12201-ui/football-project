
import numpy as np

from load_data import load_data


def analyze_points(data):
    points = np.array([int(row["points"]) for row in data])

    print("АНАЛИЗ ФУТБОЛЬНЫХ ОЧКОВ")
    print("-" * 35)

    print("Среднее количество очков:", round(np.mean(points), 2))
    print("Максимальное количество очков:", np.max(points))
    print("Минимальное количество очков:", np.min(points))
    print("Медиана:", np.median(points))
    print("Стандартное отклонение:", round(np.std(points), 2))


if __name__ == "__main__":
    data = load_data("data/source.csv")
    analyze_points(data)
    