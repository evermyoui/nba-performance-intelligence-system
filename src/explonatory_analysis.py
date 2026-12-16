import matplotlib.pyplot as plt
import seaborn as sns

def eda(df_cleaned):
    df_cleaned = df_cleaned.copy()

    print(df_cleaned.shape)
    df_cleaned.info()
    print(df_cleaned.sample(5))
    print(df_cleaned.describe())

    print('3PM > 3PA:', (df_cleaned['three_pointers_made'] > df_cleaned['three_pointers_attempted']).sum())
    print('FGM > FGA:', (df_cleaned['field_goals_made'] > df_cleaned['field_goals_attempted']).sum())
    print('FTM > FTA:', (df_cleaned['free_throws_made'] > df_cleaned['free_throws_attempted']).sum())
    print('Minutes out of range:', (~df_cleaned['minutes_played'].between(0, 48)).sum())

    num_cols = ['minutes_played', 'points', 'rebounds', 'assists', 'steals', 'blocks', 'turnovers']
    # df_cleaned[num_cols].hist(bins=20, figsize=(14, 8))
    # plt.tight_layout()
    # plt.show()

    # sns.boxplot(data=df_cleaned[num_cols], orient='h')
    # plt.show()

    player_stats = (
    df_cleaned
        .groupby(['player_id', 'player_name'])
        .agg(
          games=('game_id', 'count'), 
          avg_points=('points', 'mean'), 
          avg_minutes=('minutes_played', 'mean')
        )
        .query('games >= 10')
        .sort_values('avg_points', ascending=False)
    )
    print(player_stats.head(10))

    sns.scatterplot(data=df_cleaned, x='minutes_played', y='points', alpha=0.3)
    # plt.show()

    sns.heatmap(df_cleaned[
        num_cols + ['field_goals_attempted', 'free_throws_attempted']
        ].corr(), annot=True, fmt='.2f', cmap='coolwarm')
    # plt.show()

    df_cleaned.groupby(
        'game_date')['points'].mean(
        ).plot(
            figsize=(10, 4)
      )
    # plt.show()