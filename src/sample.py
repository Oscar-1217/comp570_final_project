import pandas as pd
def proportional_sample(
    news: pd.DataFrame,
    target_size: int,
    date_column: str = "published_at",
    seed: int = 570
) -> pd.DataFrame:

    news = news.copy()

    news[date_column] = pd.to_datetime(
        news[date_column], errors="coerce"
    )

    # Exclude articles without valid publication dates
    news = news.dropna(subset=[date_column])

    # Stratify by month
    news["_month"] = news[date_column].dt.to_period("M")

    monthly_counts = news.groupby("_month").size()

    if target_size > len(news):
        raise ValueError("Target size exceeds dataset size.")

    # Proportional allocation
    raw_allocation = (
        monthly_counts / monthly_counts.sum() * target_size
    )

    allocation = raw_allocation.astype(int)

    remaining = target_size - allocation.sum()

    remainders = (
        raw_allocation - allocation
    ).sort_values(ascending=False)

    allocation.loc[remainders.index[:remaining]] += 1

    # Sample each month
    sampled = pd.concat([
        group.sample(
            n=int(allocation.loc[month]),
            random_state=seed
        )
        for month, group in news.groupby("_month")
    ])

    return (
        sampled
        .sample(frac=1, random_state=seed)
        .drop(columns=["_month"])
    )
