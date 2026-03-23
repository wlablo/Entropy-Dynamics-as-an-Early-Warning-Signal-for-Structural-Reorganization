import argparse
import numpy as np
import pandas as pd

def shannon_entropy(counts):
    counts = np.asarray(counts, dtype=float)
    total = counts.sum()
    if total == 0:
        return 0.0
    p = counts / total
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())

def rolling_entropy(df, window="6H", step="1H"):
    start = df["publish_date"].min().floor("H")
    end = df["publish_date"].max().ceil("H")
    windows = []
    t = start
    while t + pd.Timedelta(window) <= end:
        sub = df[(df["publish_date"] >= t) & (df["publish_date"] < t + pd.Timedelta(window))]
        counts = sub["normalized_content"].value_counts()
        windows.append(
            {
                "window_start": t,
                "window_end": t + pd.Timedelta(window),
                "events": len(sub),
                "unique_authors": sub["author"].nunique(),
                "unique_message_forms": sub["normalized_content"].nunique(),
                "shannon_message_entropy": shannon_entropy(counts.values),
            }
        )
        t = t + pd.Timedelta(step)
    out = pd.DataFrame(windows)
    out["delta_entropy"] = out["shannon_message_entropy"].diff()
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Processed CSV file")
    parser.add_argument("--window", default="6H")
    parser.add_argument("--step", default="1H")
    parser.add_argument("--output", default="data/processed/rolling_entropy_starter_output.csv")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    df["publish_date"] = pd.to_datetime(df["publish_date"], utc=True)
    out = rolling_entropy(df, window=args.window, step=args.step)
    out.to_csv(args.output, index=False)
    print(f"Saved {len(out)} window summaries to {args.output}")

if __name__ == "__main__":
    main()
