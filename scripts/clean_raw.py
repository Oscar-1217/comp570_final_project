import pandas as pd
import argparse

def remove_duplicate(news):
    # Convert publication date to datetime
    news["published_at"] = pd.to_datetime(
        news["published_at"],
        errors="coerce",
        utc=True
    )

    # Sort by publication date (earliest first)
    news = news.sort_values(
        by="published_at",
        ascending=True
    )

    # Normalize title and content
    news["normalized_title"] = (
        news["title"]
        .fillna("")
        .str.strip()
        .str.lower()
    )

    news["normalized_content"] = (
        news["content"]
        .fillna("")
        .str.strip()
        .str.lower()
    )

    # Remove duplicates by title
    unique_news = news.drop_duplicates(
        subset="normalized_title",
        keep="first"
    )

    # Remove duplicates by content
    unique_news = unique_news.drop_duplicates(
        subset="normalized_content",
        keep="first"
    )

    # Remove temporary columns
    unique_news = unique_news.drop(
        columns=["normalized_title", "normalized_content"]
    )

    return unique_news

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i",
                        "--input_file",
                        default="../data/raw/raw_news.csv",
                        help="Input raw CSV file")
    parser.add_argument("-o",
                        "--output_file",
                        default="../data/raw/unique_news.csv",
                        help="Output CSV file")
    args = parser.parse_args()
    raw_csv = args.input_file

    news = pd.read_csv(raw_csv)

    unique_news = remove_duplicate(news)
    unique_news.to_csv(
        args.output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Original articles: {len(news)}")
    print(f"Unique articles: {len(unique_news)}")
    print(f"Duplicates removed: {len(news) - len(unique_news)}")

    unique_source = unique_news["source_name"].unique()
    print(unique_source)
if __name__ == "__main__":
    main()
