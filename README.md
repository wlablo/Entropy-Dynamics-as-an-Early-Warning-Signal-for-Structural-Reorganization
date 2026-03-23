# Entropy Dynamics Repository

Repository accompanying the manuscript on early detection of structural reorganization in online communication networks.

## What is included

- `manuscript/entropy_dynamics_manuscript.pdf` – submitted manuscript
- `figures/` – exported figures used in the paper draft
- `data/processed/oct2017_all_posts.csv` – October 2017 slice from the 9 IRAhandle CSV files
- `data/processed/oct2017_repeated_content.csv` – repeated-content subset after basic normalization
- `data/raw/source_data_manifest.csv` – inventory of the 9 raw source files
- `code/build_processed_data.py` – rebuilds processed datasets from the raw CSV files
- `code/rolling_entropy_starter.py` – starter pipeline for windowed account–content analysis
- `docs/data_description.md` – exact description of the fields used here
- `docs/repository_notes.md` – scope, limitations, and next steps

## Recommended use note

This repository contains a **processed research subset** prepared from the uploaded `IRAhandle_tweets_1.csv` ... `IRAhandle_tweets_9.csv` files.
It is the most practical GitHub format because it stays lightweight while preserving the analysis-ready slice discussed in the manuscript.

## Processed datasets

### `oct2017_all_posts.csv`
All rows whose `publish_date` is in the range `2017-10-01` to `2017-10-31 23:59:59 UTC`.

### `oct2017_repeated_content.csv`
Subset of `oct2017_all_posts.csv` where the normalized text form appears at least twice.

Normalization used here:
1. lowercase
2. remove URLs
3. collapse repeated whitespace

This approximates the repeated message-form stream described in the manuscript.

## Minimal reproduction path

```bash
python code/build_processed_data.py --raw-dir /path/to/raw_csvs --out-dir data/processed
python code/rolling_entropy_starter.py --input data/processed/oct2017_repeated_content.csv
```
