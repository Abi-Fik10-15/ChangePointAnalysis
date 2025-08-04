import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def load_series(csv_path):
    df = pd.read_csv(csv_path, parse_dates=['timestamp'])
    df = df.sort_values('timestamp').reset_index(drop=True)
    return df

def normalize_series(df, column='value'):
    scaler = StandardScaler()
    df = df.copy()
    df[column] = scaler.fit_transform(df[[column]])
    return df, scaler

def save_processed(df, out_path):
    df.to_csv(out_path, index=False)
