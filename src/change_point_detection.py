import argparse
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import ruptures as rpt
from src.data_preprocessing import load_series, normalize_series, save_processed
from src.utils import set_seed

SEED = 42

def generate_synthetic(n=500, change_pts=[150, 300]):
    set_seed(SEED)
    signal = np.zeros(n)
    levels = [0, 5, -3]
    prev = 0
    for i, cp in enumerate(change_pts + [n]):
        level = levels[i]
        signal[prev:cp] = level + np.random.normal(0, 1, cp - prev)
        prev = cp
    timestamps = pd.date_range(start='2020-01-01', periods=n, freq='D')
    return pd.DataFrame({'timestamp': timestamps, 'value': signal})

def detect_change_points(series, model='l2', pen=10):
    algo = rpt.Pelt(model=model).fit(series)
    result = algo.predict(pen=pen)
    return result

def plot_with_cps(df, cps, out_path):
    fig, ax = plt.subplots(figsize=(8,4))
    ax.plot(df['timestamp'], df['value'], label='Series')
    for cp in cps:
        if cp < len(df):
            ax.axvline(df['timestamp'].iloc[cp], color='red', linestyle='--', label='Change Point' if cp==cps[0] else '')
    ax.set_title('Change Point Detection')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_path)
    print(f"Saved plot to {out_path}")

def main():
    parser = argparse.ArgumentParser(description='Change point detection on time series.')
    parser.add_argument('--input', type=str, default=None, help='Path to input CSV. If omitted, synthetic data is generated.')
    parser.add_argument('--output', type=str, default='results/plots/changepoint.png', help='Output plot path.')
    args = parser.parse_args()
    set_seed(SEED)

    if args.input is None:
        df = generate_synthetic()
    else:
        df = load_series(args.input)
    df, _ = normalize_series(df)
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    cps = detect_change_points(df['value'].values, pen=5)
    plot_with_cps(df, cps, args.output)
    save_processed(df, 'data/processed/timeseries_normalized.csv')

if __name__ == '__main__':
    main()
