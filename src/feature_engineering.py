import pandas as pd

def calculate_basketball_metrics(df_cleaned):
    df_cleaned = df_cleaned.copy()

    # field goal %
    df_cleaned['fg_pct'] = (
        df_cleaned['field_goals_made'].div(df_cleaned['field_goals_attempted'].where(df_cleaned['field_goals_attempted'] != 0)).mul(100)
    )

    # 3pt %
    df_cleaned['3pt_pct'] = (
        df_cleaned['three_pointers_made'].div(df_cleaned['three_pointers_attempted'].where(df_cleaned['three_pointers_attempted'] != 0)).mul(100)
    )

    return df_cleaned.round(2)