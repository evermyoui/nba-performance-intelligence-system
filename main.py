from src.data_loader import (
    load_stats_data
)

df_data_load = load_stats_data('./data/raw/nba_player_games_raw.csv')

print(df_data_load.head())