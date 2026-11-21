import pandas as pd
import json
from src.filter import remove_duplicate, normalize_url


def main():
    # Read MBFC JSON
    with open("./data/raw/mbfc.json", "r", encoding="utf-8") as f:
        mbfc = json.load(f)

    mbfc_df = pd.DataFrame(mbfc)
    mbfc_df["normalized_url"] = mbfc_df["Source URL"].apply(normalize_url)

    # Read unique news
    news = pd.read_csv("./data/raw/raw_news.csv")
    unique_news = remove_duplicate(news)
    unique_news["normalized_url"] = unique_news["source_url"].apply(normalize_url)

    sources = unique_news["normalized_url"].dropna().unique().tolist()

    # Match sources
    source_df = mbfc_df[
        mbfc_df["normalized_url"].isin(sources)
    ]

    # Select required columns
    columns = [
        "Source",
        "Source URL",
        "Bias",
        "Factual Reporting",
        "Credibility",
        "Factual Score",
        "Political Bias"
    ]

    source_df = source_df[columns]

    # Save matched sources
    source_df.to_csv(
        "./data/raw/source_credibility.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Find unmatched sources
    matched = set(mbfc_df["normalized_url"].dropna())
    unmatched = set(sources) - matched

    # Save unmatched sources for manual checking
    unmatched_df = pd.DataFrame(
        sorted(unmatched),
        columns=["Source URL"]
    )

    unmatched_df.to_csv(
        "./data/raw/unmatched_sources.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Matched sources: {len(source_df)}")
    print(f"Unmatched sources: {len(unmatched_df)}")


if __name__ == "__main__":
    main()