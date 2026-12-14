import pandas as pd

def clean_stats_data(df):
    df = df.copy()
    df = df.drop_duplicates()

    date_columns = [
        'game_date',
    ]
    numeric_columns = [
        'minutes_played',
        'points',
        'rebounds',
        'assists',
        'steals',
        'blocks',
        'turnovers', 
        'field_goals_made', 
        'field_goals_attempted',
        'three_pointers_made', 
        'three_pointers_attempted', 
        'free_throws_made',
        'free_throws_attempted'
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(
            df[col],
            errors='coerce'
        )

    for col in numeric_columns:
            df[col] = pd.to_datetime(
                df[col],
                errors='coerce'
        )

    return df