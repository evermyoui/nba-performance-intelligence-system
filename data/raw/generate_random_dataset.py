import random
import pandas as pd

random.seed(42)

nba_teams = [
    "Atlanta Hawks",
    "Boston Celtics",
    "Brooklyn Nets",
    "Charlotte Hornets",
    "Chicago Bulls",
    "Cleveland Cavaliers",
    "Dallas Mavericks",
    "Denver Nuggets",
    "Detroit Pistons",
    "Golden State Warriors",
    "Houston Rockets",
    "Indiana Pacers",
    "LA Clippers",
    "Los Angeles Lakers",
    "Memphis Grizzlies",
    "Miami Heat",
    "Milwaukee Bucks",
    "Minnesota Timberwolves",
    "New Orleans Pelicans",
    "New York Knicks",
    "Oklahoma City Thunder",
    "Orlando Magic",
    "Philadelphia 76ers",
    "Phoenix Suns",
    "Portland Trail Blazers",
    "Sacramento Kings",
    "San Antonio Spurs",
    "Toronto Raptors",
    "Utah Jazz",
    "Washington Wizards",
]

rows = []

for game_id in range(1, 6):

    home_team, away_team = random.sample(nba_teams, 2)

    home_points = random.randint(105, 119)
    away_points = random.randint(105, 119)

    home_result = "Win" if home_points > away_points else "Loss"
    away_result = "Win" if away_points > home_points else "Loss"

    rows.append({
        'game_id': game_id,
        'team': home_team,
        'opponent': away_team,
        'points': home_points,
        'result': home_result
    })

    rows.append({
            'game_id': game_id,
            'team': away_team,
            'opponent': home_team,
            'points': away_points,
            'result': away_result
    })

df = pd.DataFrame(rows)

print(df)