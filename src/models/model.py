import pandas as pd 
from src.utils.clean import clean_data

def impact_negtive()-> pd.DataFrame:
    df = clean_data()
    df = df[['avg_daily_usage_hours','overall_impact','sleep_hours_per_night']]

    df_filter = df[df['overall_impact'] == 'Negative']

    return df_filter
        
def min_hours()->pd.DataFrame:
    df = impact_negtive()

    min_data = df['avg_daily_usage_hours'].min()

    print(min_data)

    
def model()-> pd.DataFrame:
    df = min_hours()
    return df

