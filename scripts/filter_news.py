import pandas as pd
import argparse
from src.filter import remove_duplicate, filter_news, normalize_url
from src.sample import proportional_sample

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i",
                        "--input_file",
                        default="./data/raw/raw_news.csv",
                        help="Input raw CSV file")
    parser.add_argument("-o",
                        "--output_file",
                        default="./data/final_news.csv",
                        help="Output CSV file")
    args = parser.parse_args()
    raw_csv = args.input_file

    news = pd.read_csv(raw_csv)

    # remove duplicates
    unique_news = remove_duplicate(news)

    print("==================Remove duplicates==================")
    print(f"Original articles: {len(news)}")
    print(f"Unique articles: {len(unique_news)}")
    print(f"Duplicates removed: {len(news) - len(unique_news)}")

    # join credibility with unique_news
    cred = pd.read_csv("./data/raw/source_credibility.csv")
    unique_news["normalized_url"] = unique_news["source_url"].apply(normalize_url)
    cred["normalized_url"] = cred["Source URL"].apply(normalize_url)
    merged_news = unique_news.merge(
        cred,
        on="normalized_url",
        how="left"
    )

    # Remove redundant columns
    merged_news = merged_news.drop(
        columns=["Source URL", "normalized_url"]
    )

    # filter news
    filtered_news = filter_news(merged_news, credibility="High", factual_reporting="High")

    filtered_news.to_csv(
        args.output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print("==================Filtering==================")
    print(f"Articles after filtering: {len(filtered_news)}")
    print(f"Articles removed: {len(merged_news) - len(filtered_news)}")

    # final sampling
    seed = 1
    final_news = proportional_sample(filtered_news, seed=seed, target_size=1000)

    # drop columns
    final_news = final_news.drop(columns=["content", "url", "lang", "source_url", "Factual Score", "source_name", "source_country"])
    
    # save csv
    final_news.to_csv(
        args.output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print("==================Final Dataset==================")
    print(f"Final articles: {len(final_news)}")
    print(f"Output: {args.output_file}")

if __name__ == "__main__":
    main()
