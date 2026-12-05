from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[2]/"data/raw/transactions.csv"
def load_data(limit=50000):
    df=pd.read_csv(DATA,nrows=limit)
    df["timestamp"]=pd.to_datetime(df["timestamp"],errors="coerce")
    return df
