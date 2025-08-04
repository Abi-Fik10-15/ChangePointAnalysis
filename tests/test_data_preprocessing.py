import pandas as pd
import numpy as np
from src.data_preprocessing import normalize_series
def test_normalize_series():
    df = pd.DataFrame({'timestamp': pd.date_range('2020-01-01', periods=5), 'value': [1,2,3,4,5]})
    norm_df, scaler = normalize_series(df, column='value')
    assert abs(norm_df['value'].mean()) < 1e-6
    assert np.isclose(norm_df['value'].std(ddof=0), 1.0), 'Std should be 1 after scaling'
