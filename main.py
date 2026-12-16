from src.data_loader import (
    load_stats_data
)

from src.cleaning import (
    clean_stats_data, 
    save_clean_data
)

from src.feature_engineering import (
    calculate_basketball_metrics
)

from src.explonatory_analysis import (
    eda
)

RAW_PATH = './data/raw/nba_player_games_raw.csv'
CLEANED_PATH = './data/cleaned/nba_player_games_cleaned.csv'
PROCESSED_PATH = './data/processed/nba_player_games_processed.csv'

df_data_load = load_stats_data(RAW_PATH)

df_data_clean = clean_stats_data(df_data_load)
save_clean_data(df_data_clean, CLEANED_PATH)

df_bball_metrics = calculate_basketball_metrics(df_data_clean)
save_clean_data(df_bball_metrics, PROCESSED_PATH)

df_eda = eda(df_bball_metrics)
df_eda