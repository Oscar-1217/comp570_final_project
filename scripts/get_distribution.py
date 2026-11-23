import pandas as pd
import os

def get_distribution(df, column):
    """Get count and percentage distribution of a column."""

    values = (
        df[column]
        .astype("string")
        .fillna("(Missing)")
    )

    stats = (
        values.value_counts()
        .rename_axis(column)
        .reset_index(name="Count")
    )

    stats["Percentage"] = (
        stats["Count"] / len(df) * 100
    ).round(2)

    return stats


def get_monthly_distribution(df):
    """Get count and percentage distribution by publication month."""

    dates = pd.to_datetime(
        df["published_at"],
        errors="coerce"
    )

    months = (
        dates.dt.to_period("M")
        .astype("string")
        .fillna("(Missing)")
    )

    stats = (
        months.value_counts()
        .rename_axis("Month")
        .reset_index(name="Count")
        .sort_values("Month")
    )

    stats["Percentage"] = (
        stats["Count"] / len(df) * 100
    ).round(2)

    return stats

def main():
    input_file = "./data/final_news.csv"
    output_dir = "./data/distribution"

    os.makedirs(output_dir, exist_ok=True)

    news = pd.read_csv(input_file)

    print(f"Total articles: {len(news)}")

    # Search country distribution
    country_stats = get_distribution(
        news, "search_country"
    )

    country_stats.to_csv(
        f"{output_dir}/country_distribution.csv",
        index=False
    )

    # Source distribution
    source_stats = get_distribution(
        news, "Source"
    )

    source_stats.to_csv(
        f"{output_dir}/source_distribution.csv",
        index=False
    )

    # Monthly distribution
    monthly_stats = get_monthly_distribution(news)

    monthly_stats.to_csv(
        f"{output_dir}/monthly_distribution.csv",
        index=False
    )

    # Political bias by source
    bias_by_source = (
        news.groupby(["Source", "Political Bias"])
        .size()
        .reset_index(name="Count")
    )

    bias_by_source.to_csv(
        "./data/distribution/political_bias_by_source.csv"
    )
    
    # Display results
    print("\n========== Country Distribution ==========")
    print(country_stats.to_string(index=False))

    print("\n========== Source Distribution ==========")
    print(source_stats.to_string(index=False))

    print("\n========== Monthly Distribution ==========")
    print(monthly_stats.to_string(index=False))

    print(f"\nStatistics saved to: {output_dir}")


if __name__ == "__main__":
    main()
