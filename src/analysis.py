
from load_data import load_data


def calculate_average_points(data):
    points = []

    for row in data:
        points.append(int(row["points"]))

    return sum(points) / len(points)


def find_best_team(data):
    return max(data, key=lambda row: int(row["points"]))


def calculate_goal_difference(data):
    differences = []

    for row in data:
        goals_for = int(row["goals_for"])
        goals_against = int(row["goals_against"])

        differences.append(goals_for - goals_against)

    return differences


def compare_teams(data, team1, team2):
    points1 = []
    points2 = []

    for row in data:
        if row["team"] == team1:
            points1.append(int(row["points"]))

        if row["team"] == team2:
            points2.append(int(row["points"]))

    average1 = sum(points1) / len(points1)
    average2 = sum(points2) / len(points2)

    return average1, average2


def calculate_points_by_season(data):
    seasons = {}

    for row in data:
        season = row["season"]
        points = int(row["points"])

        if season not in seasons:
            seasons[season] = 0

        seasons[season] += points

    return seasons


def calculate_win_percentage(data):
    total_wins = 0
    total_matches = 0

    for row in data:
        total_wins += int(row["won"])
        total_matches += int(row["played"])

    return total_wins / total_matches * 100


if __name__ == "__main__":
    data = load_data("data/source.csv")

    average = calculate_average_points(data)
    best = find_best_team(data)
    differences = calculate_goal_difference(data)

    arsenal, liverpool = compare_teams(
        data, "Arsenal", "Liverpool"
    )

    seasons = calculate_points_by_season(data)
    win_percentage = calculate_win_percentage(data)

    with open("results/answers.txt", "w", encoding="utf-8") as file:

        file.write("ФУТБОЛЬНАЯ СТАТИСТИКА\n")
        file.write("=" * 40 + "\n\n")

        file.write("1. Количество записей: " + str(len(data)) + "\n")

        file.write(
            "2. Среднее количество очков: "
            + str(round(average, 2)) + "\n"
        )

        file.write(
            "3. Лучшая команда и сезон: "
            + best["team"] + ", "
            + best["season"] + ", "
            + best["points"] + " очков\n"
        )

        file.write("\n4. Сумма очков по сезонам:\n")

        for season in sorted(seasons):
            file.write(
                season + ": " + str(seasons[season]) + "\n"
            )

        file.write("\n5. Сравнение Arsenal и Liverpool:\n")
        file.write(
            "Arsenal (среднее за сезон): "
            + str(round(arsenal, 2)) + "\n"
        )
        file.write(
            "Liverpool (среднее за сезон): "
            + str(round(liverpool, 2)) + "\n"
        )

        file.write(
            "\n6. Процент побед: "
            + str(round(win_percentage, 2)) + "%\n"
        )

    print("Результаты сохранены в results/answers.txt")