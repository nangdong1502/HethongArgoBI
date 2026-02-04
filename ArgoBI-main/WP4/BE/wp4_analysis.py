import pandas as pd
from wp4_repository import get_all_seasons

def analyze_factors():
    rows = get_all_seasons()
    
    df = pd.DataFrame(rows, columns=[
        "season_id","crop","start","end","stage",
        "temp","rain","humidity","weather_score","care_score"
    ])

    corr = df[["temp","rain","humidity","weather_score","care_score"]].corr()["weather_score"]

    return corr.round(2).to_dict()
