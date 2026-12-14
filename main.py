from src.data_loader import (
    load_stats_data
)

from src.cleaning import (
    clean_stats_data, 
    save_clean_data
)

RAW_PATH = './data/raw/nba_player_games_raw.csv'
CLEANED_PATH = './data/cleaned/nba_player_games_cleaned.csv'

df_data_load = load_stats_data(RAW_PATH)

df_data_clean = clean_stats_data(df_data_load)

save_clean_data(df_data_clean, CLEANED_PATH)