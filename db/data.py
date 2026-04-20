import pandas as pd 
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE = os.getenv('data')


def data()-> pd.DataFrame:
    data = pd.read_csv(DATABASE)
    return data