
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import altair as alt 

st.set_page_config(
    page_title="Football Dashboard",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ FOOTBALL STATISTICS")
st.subheader("English Premier League")

# Загрузка данных
data = pd.read_csv("data/source.csv")

# Основные показатели
col1, col2, col3 = st.columns(3)

col1.metric("Количество записей", len(data))
col2.metric("Среднее количество очков", round(data["points"].mean(), 2))
col3.metric("Максимум очков", data["points"].max())

st.divider()

# График очков по сезонам
st.subheader("Очки команд по сезонам")

fig, ax = plt.subplots(figsize=(12, 5))
ax.scatter(data["season"], data["points"])
ax.set_xlabel("Season")
ax.set_ylabel("Points")
ax.tick_params(axis="x", rotation=90)
ax.grid(True)

st.pyplot(fig)

st.divider()

# Сравнение Arsenal и Liverpool
st.subheader("Arsenal vs Liverpool")
# Фильтр по командам
team_list = sorted(data["team"].unique())

selected_team = st.selectbox(
    "Выберите команду:",
    team_list
)

team_data = data[data["team"] == selected_team]

st.write("Количество записей:", len(team_data))
st.write("Среднее количество очков:", round(team_data["points"].mean(), 2))
st.write("Максимальное количество очков:", team_data["points"].max())


# График выбранной команды
st.subheader(f"Статистика {selected_team} по сезонам")

team_seasons = team_data.groupby("season")["points"].mean()

st.bar_chart(team_seasons)

st.divider()

# Сравнение двух команд
st.subheader("Сравнение двух команд")

all_teams = sorted(data["team"].dropna().unique())

col1, col2 = st.columns(2)

with col1:
    team1 = st.selectbox(
        "Первая команда:",
        all_teams,
        index=0
    )

with col2:
    team2 = st.selectbox(
        "Вторая команда:",
        all_teams,
        index=1
    )


# Получаем данные каждой команды отдельно
team1_data = data[data["team"] == team1]
team2_data = data[data["team"] == team2]

# Считаем среднее количество очков
avg1 = team1_data["points"].mean()
avg2 = team2_data["points"].mean()

# Заголовок сравнения
st.subheader(f"{team1} vs {team2}")

# Создаём таблицу для графика
chart_data = pd.DataFrame({
    "Команда": [team1, team2],
    "Средние очки": [avg1, avg2]
})

# Постоянные цвета команд
palette = [
    "#8A2BE2",
    "#FF4500",
    "#3498DB",
    "#2ECC71",
    "#F1C40F",
    "#E84393",
    "#00CEC9",
    "#6C5CE7"
]

all_teams = sorted(data["team"].dropna().unique())

team_color_map = {
    team: palette[i % len(palette)]
    for i, team in enumerate(all_teams)
}

# Строим график


chart = alt.Chart(chart_data).mark_bar(
    cornerRadiusTopLeft=8,
    cornerRadiusTopRight=8
).encode(
    x=alt.X(
        "Команда:N",
        sort=[team1, team2],
        title="Команда"
    ),
    y=alt.Y(
        "Средние очки:Q",
        title="Среднее количество очков"
    ),
    color=alt.Color(
        "Команда:N",
        scale=alt.Scale(
            domain=[team1, team2],
            range=[
                team_color_map[team1],
                team_color_map[team2]
            ]
        ),
        legend=alt.Legend(
            title="Команды",
            orient="top",
            direction="horizontal",
            labelFontSize=12,
            titleFontSize=13
)
    ),
    tooltip=[
        alt.Tooltip("Команда:N", title="Команда"),
        alt.Tooltip(
            "Средние очки:Q",
            title="Средние очки",
            format=".2f"
        )
    ]
)


st.altair_chart(chart, use_container_width=True)

# Динамика результатов команд по сезонам
st.divider()
st.subheader(f"Динамика {team1} и {team2} по сезонам")

# Получаем данные двух команд
season_data = data[
    data["team"].isin([team1, team2])
].copy()

# Считаем среднее количество очков
season_data = (
    season_data
    .groupby(["season", "team"], as_index=False)["points"]
    .mean()
)

# Список доступных сезонов
available_seasons = sorted(
    season_data["season"].dropna().unique()
)

# Выбор периода
period = st.selectbox(
    "Выберите период:",
    [
        "Последние 5 сезонов",
        "Последние 10 сезонов",
        "Вся история АПЛ"
    ]
)

# Определяем количество сезонов
if period == "Последние 5 сезонов":
    selected_seasons = available_seasons[-5:]

elif period == "Последние 10 сезонов":
    selected_seasons = available_seasons[-10:]

else:
    selected_seasons = available_seasons

# Фильтруем данные
season_data = season_data[
    season_data["season"].isin(selected_seasons)
]


# Строим линейный график
season_chart = alt.Chart(season_data).mark_line(
    point=True,
    strokeWidth=3
).encode(
    x=alt.X(
        "season:N",
        title="Сезон",
        sort=selected_seasons
    ),
    y=alt.Y(
        "points:Q",
        title="Среднее количество очков"
    ),
    color=alt.Color(
        "team:N",
        scale=alt.Scale(
            domain=[team1, team2],
            range=[
                team_color_map[team1],
                team_color_map[team2]
            ]
        ),
        legend=alt.Legend(title="Команды")
    ),
    tooltip=[
        alt.Tooltip("team:N", title="Команда"),
        alt.Tooltip("season:N", title="Сезон"),
        alt.Tooltip("points:Q", title="Очки", format=".2f")
    ]
)

st.altair_chart(
    season_chart,
    use_container_width=True
)



# Выводим результаты
st.write(f"Среднее количество очков {team1}: {avg1:.2f}")
st.write(f"Среднее количество очков {team2}: {avg2:.2f}")

if avg1 > avg2:
    st.success(f"{team1} набирает больше очков!")
elif avg2 > avg1:
    st.success(f"{team2} набирает больше очков!")
else:
    st.info("У команд одинаковый средний результат.")

