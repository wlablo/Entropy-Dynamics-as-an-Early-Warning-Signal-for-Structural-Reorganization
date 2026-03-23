import argparse
import glob
import os
import re
import pandas as pd

USECOLS = [
    "author",
    "content",
    "publish_date",
    "language",
    "retweet",
    "account_type",
    "account_category",
]

def normalize_text(text: str) -> str:
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", required=True, help="Directory with IRAhandle_tweets_*.csv")
    parser.add_argument("--out-dir", required=True, help="Output directory for processed CSV files")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(args.raw_dir, "IRAhandle_tweets_*.csv")))
    if not files:
        raise FileNotFoundError("No IRAhandle_tweets_*.csv files found")

    parts = []
    for path in files:
        df = pd.read_csv(path, usecols=USECOLS)
        df["publish_date"] = pd.to_datetime(df["publish_date"], errors="coerce", utc=True)
        mask = (df["publish_date"] >= "2017-10-01") & (df["publish_date"] < "2017-11-01")
        parts.append(df.loc[mask].copy())

    oct_df = pd.concat(parts, ignore_index=True)
    oct_df["normalized_content"] = oct_df["content"].map(normalize_text)

    freq = oct_df["normalized_content"].value_counts()
    repeated = oct_df[oct_df["normalized_content"].isin(freq[freq >= 2].index)].copy()

    oct_df.to_csv(os.path.join(args.out_dir, "oct2017_all_posts.csv"), index=False)
    repeated.to_csv(os.path.join(args.out_dir, "oct2017_repeated_content.csv"), index=False)

    print(f"Saved {len(oct_df)} rows to oct2017_all_posts.csv")
    print(f"Saved {len(repeated)} rows to oct2017_repeated_content.csv")

if __name__ == "__main__":
    main()
