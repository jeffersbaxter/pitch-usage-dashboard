import pandas as pd
from pybaseball import statcast_pitcher
from functools import lru_cache
from datetime import datetime

@lru_cache(maxsize=16)
def load_pitcher_data(mlbam_id, start_year=2023, end_year=2025):
    """Load Statcast pitch-level data for a pitcher across multiple seasons."""
    frames = []
    for year in range(start_year, end_year + 1):
        data = statcast_pitcher(f"{year}-03-01", f"{year}-11-30", mlbam_id)
        if data is not None and not data.empty:
            frames.append(data)
    if frames:
        print(frames[0]["events"][0])
        df = pd.concat(frames, ignore_index=True)
        df["game_date"] = pd.to_datetime(df["game_date"])
        return df
    return pd.DataFrame()
