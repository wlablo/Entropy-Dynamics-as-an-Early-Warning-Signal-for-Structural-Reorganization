# Data description

## Raw source files
The raw material consists of 9 CSV files named:

- IRAhandle_tweets_1.csv
- IRAhandle_tweets_2.csv
- IRAhandle_tweets_3.csv
- IRAhandle_tweets_4.csv
- IRAhandle_tweets_5.csv
- IRAhandle_tweets_6.csv
- IRAhandle_tweets_7.csv
- IRAhandle_tweets_8.csv
- IRAhandle_tweets_9.csv

All 9 files share the same schema:

- external_author_id
- author
- content
- region
- language
- publish_date
- harvested_date
- following
- followers
- updates
- post_type
- account_type
- new_june_2018
- retweet
- account_category

## Fields kept in the processed subset

- `author`
- `content`
- `publish_date`
- `language`
- `retweet`
- `account_type`
- `account_category`
- `normalized_content`

## Construction rules

### `oct2017_all_posts.csv`
Rows from all nine raw CSV files where:
- `publish_date >= 2017-10-01 00:00:00 UTC`
- `publish_date < 2017-11-01 00:00:00 UTC`

### `oct2017_repeated_content.csv`
Rows from `oct2017_all_posts.csv` where the basic normalized content string appears at least twice.

Normalization:
- lowercase
- remove URLs matching `http(s)://...` and `www....`
- collapse repeated spaces
- trim edges

## Important limitation
This repository does **not** contain a fully reconstructed retweet diffusion graph.
It contains tweet-level records and a processed repeated-content stream suitable for rebuilding account–content and account–account projections.
