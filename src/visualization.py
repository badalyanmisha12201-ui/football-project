
import matplotlib.pyplot as plt
from load_data import load_data

def plot_average_points(data):
    season_points = {}

    for row in data:
        season = row["season"]
        points = int(row["points"])

        if season not in season_points:
            season_points[season] = []

        season_points[season].append(points)

    seasons = sorted(season_points.keys())
    averages = []

    for season in seasons:
        average = sum(season_points[season]) / len(season_points[season])
        averages.append(average)

    plt.figure(figsize=(12, 6))
    plt.plot(seasons, averages, marker="o")

    plt.title("Average Football Points by Season")
    plt.xlabel("Season")
    plt.ylabel("Average Points")
    plt.xticks(rotation=90)
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("charts/points_by_season.png")
    plt.show()

def plot_team_comparison(data):
    teams = ["Arsenal", "Liverpool"]
    averages = []

    for team in teams:
        points = [
            int(row["points"])
            for row in data
            if row["team"] == team
        ]

        averages.append(sum(points) / len(points))

    plt.figure(figsize=(8, 5))
    plt.bar(teams, averages)

    plt.title("Arsenal vs Liverpool")
    plt.ylabel("Average Points")
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("charts/team_comparison.png")
    plt.show()

def plot_points_distribution(data):
    points = [int(row["points"]) for row in data]

    plt.figure(figsize=(8, 5))
    plt.hist(points, bins=15, edgecolor="black")

    plt.title("Distribution of Football Points")
    plt.xlabel("Points")
    plt.ylabel("Number of Teams")
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("charts/points_distribution.png")
    plt.show()

def plot_goals_comparison(data):
    season_goals = {}

    for row in data:
        season = row["season"]
        goals_for = int(row["goals_for"])
        goals_against = int(row["goals_against"])

        if season not in season_goals:
            season_goals[season] = {"for": [], "against": []}

        season_goals[season]["for"].append(goals_for)
        season_goals[season]["against"].append(goals_against)

    seasons = sorted(season_goals.keys())

    average_for = [
        sum(season_goals[s]["for"]) / len(season_goals[s]["for"])
        for s in seasons
    ]

    average_against = [
        sum(season_goals[s]["against"]) / len(season_goals[s]["against"])
        for s in seasons
    ]

    plt.figure(figsize=(12, 6))
    plt.plot(seasons, average_for, marker="o", label="Goals scored")
    plt.plot(seasons, average_against, marker="o", label="Goals conceded")

    plt.title("Average Goals Scored and Conceded by Season")
    plt.xlabel("Season")
    plt.ylabel("Average Goals")
    plt.xticks(rotation=90)
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("charts/goals_comparison.png")
    plt.show()
    
if __name__ == "__main__":
    data = load_data("data/source.csv")
    plot_average_points(data)
    plot_team_comparison(data)
    plot_points_distribution(data)
    plot_goals_comparison(data)
