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

    # points per minute
    df_cleaned['ppm'] = (
        df_cleaned['points'].div(df_cleaned['minutes_played'].where(df_cleaned['minutes_played'] != 0))
    )

    # True shooting percentage
    df_cleaned['ts_pct'] = (
        df_cleaned['points']
        .div(2 * (df_cleaned['field_goals_attempted'] + 0.44 * df_cleaned['free_throws_attempted']))
        .mul(100)
)
    metric_cols = ['fg_pct', '3pt_pct', 'ppm', 'ts_pct']
    df_cleaned[metric_cols] = df_cleaned[metric_cols].round(2)

    return df_cleaned