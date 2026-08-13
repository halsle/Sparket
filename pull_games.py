from nba_api.stats.endpoints import leaguegamefinder
import pandas as pd, time

def pull_games(attempts=6):
    for i in range(attempts):
        try:
            finder = leaguegamefinder.LeagueGameFinder(
                season_nullable="2023-24",
                league_id_nullable="00",
                season_type_nullable="Regular Season",
                timeout=90
            )
            return finder.get_data_frames()[0]
        except Exception as e:
            print(f"attempt {i+1} failed ({type(e).__name__}), retrying...")
            time.sleep(3)
    raise RuntimeError("All attempts failed — try again in a minute.")

games = pull_games()
print("Rows pulled:", len(games))

# Save so we never have to pull again
games.to_csv("nba_games_2023_24.csv", index=False)
print("Saved to nba_games_2023_24.csv")
print(games[["GAME_DATE", "MATCHUP", "WL", "PTS"]].head(10))

