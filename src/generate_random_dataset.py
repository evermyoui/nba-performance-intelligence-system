import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)

# ---------------------------------------------------------------
# Step 1: Define the basketball universe
# ---------------------------------------------------------------
TEAMS = [
    "Atlanta Hawks", "Boston Celtics", "Brooklyn Nets", "Charlotte Hornets",
    "Chicago Bulls", "Cleveland Cavaliers", "Dallas Mavericks", "Denver Nuggets",
    "Detroit Pistons", "Golden State Warriors", "Houston Rockets", "Indiana Pacers",
    "Los Angeles Clippers", "Los Angeles Lakers", "Memphis Grizzlies", "Miami Heat",
    "Milwaukee Bucks", "Minnesota Timberwolves", "New Orleans Pelicans",
    "New York Knicks", "Oklahoma City Thunder", "Orlando Magic",
    "Philadelphia 76ers", "Phoenix Suns", "Portland Trail Blazers",
    "Sacramento Kings", "San Antonio Spurs", "Toronto Raptors", "Utah Jazz",
    "Washington Wizards",
]

FIRST_NAMES = [
    "John",
    "Bob",
    "Jim",
    "Mike",
    "Chris",
    "Bill",
    "Joe",
    "Tom",
    "George",
    "Larry",
    "Paul",
    "Kevin",
    "Michael",
    "Don",
    "Jack",
    "Ed",
    "Dave",
    "Jeff",
    "Mark",
    "Tony",
    "Dick",
    "James",
    "Greg",
    "Johnny",
    "Ron",
    "Al",
    "Gary",
    "Anthony",
    "David",
    "Frank",
    "Fred",
    "Eric",
    "Robert",
    "Ben",
    "Charles",
    "Keith",
    "Jerry",
    "Kenny",
    "Marcus",
    "Matt",
    "Brian",
    "Charlie",
    "Derrick",
    "Josh",
    "Ken",
    "Ray",
    "Reggie",
    "Gene",
    "Phil",
]
LAST_NAMES = [
    "Williams", "Johnson", "Jones", "Smith", "Brown",
    "Davis", "Jackson", "Miller", "West", "Robinson",
    "Green", "Thomas", "Thompson", "Harris", "White",
    "Martin", "Anderson", "Taylor", "Moore", "Wilson",
    "Walker", "Young", "Allen", "King", "Wright",
    "Scott", "Hill", "Adams", "Baker", "Nelson",
    "Carter", "Mitchell", "Roberts", "Turner", "Phillips",
    "Campbell", "Parker", "Evans", "Edwards", "Collins",
    "Stewart", "Morris", "Murphy", "Cook", "Rogers",
    "Morgan", "Cooper", "Reed", "Bailey", "Howard"
]

ROSTER_SIZE = 12          # 5 starters + 5 bench players per team
NUM_DAYS = 174
GAMES_PER_DAY = 7
SEASON_START = date(2026, 10, 22)

# Build unique player names, then lock each player to ONE team.
all_names = [f"{f} {l}" for f in FIRST_NAMES for l in LAST_NAMES]
random.shuffle(all_names)

players = []  # list of dicts, one per player
name_iter = iter(all_names)
player_counter = 1
for team in TEAMS:
    for slot in range(ROSTER_SIZE):
        is_starter = slot < 5
        players.append({
            "player_id": f"P{player_counter:04d}",
            "player": next(name_iter),
            "team": team,
            "starter": is_starter,
            # Per-player skill traits keep each player consistent across games
            "fg2_pct": random.uniform(0.44, 0.60),
            "fg3_pct": random.uniform(0.30, 0.42),
            "ft_pct": random.uniform(0.65, 0.90),
            "three_rate": random.uniform(0.15, 0.55),   # share of FGA that are 3s
            "shot_rate": random.uniform(0.40, 0.65),    # FGA per minute
            "ft_rate": random.uniform(0.08, 0.22),      # FTA per minute
            "reb_rate": random.uniform(0.08, 0.30),     # rebounds per minute
            "ast_rate": random.uniform(0.04, 0.25),     # assists per minute
            "stl_rate": random.uniform(0.01, 0.06),     # steals per minute
            "blk_rate": random.uniform(0.00, 0.06),     # blocks per minute
            "tov_rate": random.uniform(0.03, 0.12),     # turnovers per minute
        })
        player_counter += 1

roster = {team: [p for p in players if p["team"] == team] for team in TEAMS}


# ---------------------------------------------------------------
# Step 2: Generate one realistic player-game stat line
# ---------------------------------------------------------------
def binomial(n, p):
    """Number of successes in n attempts with success probability p."""
    return sum(random.random() < p for _ in range(n))


def generate_stat_line(p):
    # Minutes: starters play more; clipped to the 0-48 regulation range
    mean_min, sd_min = (32, 5) if p["starter"] else (16, 6)
    minutes = round(min(48, max(0, random.gauss(mean_min, sd_min))), 1)
    if minutes < 1:
        return None  # did not play

    # Attempts scale with minutes (more minutes = more opportunities)
    fga = max(0, round(minutes * p["shot_rate"] * random.uniform(0.8, 1.2)))
    fg3a = binomial(fga, p["three_rate"])
    fg2a = fga - fg3a

    # Makes are drawn from attempts, so makes can never exceed attempts
    fg3m = binomial(fg3a, p["fg3_pct"])
    fg2m = binomial(fg2a, p["fg2_pct"])
    fgm = fg2m + fg3m

    fta = max(0, round(minutes * p["ft_rate"] * random.uniform(0.6, 1.4)))
    ftm = binomial(fta, p["ft_pct"])

    # Points are computed from shooting stats, never generated independently
    points = 2 * fg2m + 3 * fg3m + ftm

    rebounds = max(0, round(minutes * p["reb_rate"] * random.uniform(0.6, 1.4)))
    assists = max(0, round(minutes * p["ast_rate"] * random.uniform(0.6, 1.4)))

    steals = max(0, round(minutes * p["stl_rate"] * random.uniform(0.5, 1.8)))
    blocks = max(0, round(minutes * p["blk_rate"] * random.uniform(0.5, 1.8)))
    turnovers = max(0, round(minutes * p["tov_rate"] * random.uniform(0.5, 1.5)))

    return {
        "minutes_played": minutes,
        "points": points,
        "rebounds": rebounds,
        "assists": assists,
        "steals": steals,
        "blocks": blocks,
        "turnovers": turnovers,
        "field_goals_made": fgm,
        "field_goals_attempted": fga,
        "three_pointers_made": fg3m,
        "three_pointers_attempted": fg3a,
        "free_throws_made": ftm,
        "free_throws_attempted": fta,
    }


# ---------------------------------------------------------------
# Step 3: Generate multiple games
# ---------------------------------------------------------------
records = []
game_id = 1

for day in range(NUM_DAYS):
    game_date = SEASON_START + timedelta(days=day)
    # Each team plays at most once per date
    todays_teams = random.sample(TEAMS, GAMES_PER_DAY * 2)

    for i in range(0, len(todays_teams), 2):
        home, away = todays_teams[i], todays_teams[i + 1]

        for team, opponent in ((home, away), (away, home)):
            for p in roster[team]:
                # Bench players occasionally sit out entirely
                if not p["starter"] and random.random() < 0.15:
                    continue
                line = generate_stat_line(p)
                if line is None:
                    continue
                records.append({
                    "game_id": game_id,
                    "game_date": game_date.isoformat(),
                    "player_id": p["player_id"],
                    "player_name": p["player"],
                    "team": team,
                    "opponent": opponent,
                    **line,
                })
        game_id += 1

df = pd.DataFrame(records)

df.to_csv("data/raw/nba_player_games_raw.csv", index=False)