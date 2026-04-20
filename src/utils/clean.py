import pandas as pd
from db.data import data
import json



def change_normalize():
    df = data()
    df = df.rename(columns={"Avg_Daily_Usage_Hours":"avg_daily_usage_hours",
                   "Sleep_Hours_Per_Night":"sleep_hours_per_night",
                   "Overall_Impact":"overall_impact"})
    return df

def clean_data() -> pd.DataFrame:
    df = change_normalize()
    df.isnull().sum()
    df = df.dropna()


    return df