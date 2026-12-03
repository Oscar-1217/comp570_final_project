"""Compare topic and sentiment distributions across outlets and over time."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

BOOTSTRAP_SAMPLES = 5000
PERMUTATIONS = 5000

# A fixed seed gives the same results every time the script is run.
RANDOM_SEED = 570

# Outlets and political-bias groups with fewer articles than this are left out.
MIN_ARTICLES = 30


def load_articles():
    """Join the final labels to the outlet, country, political bias, and month."""
    annotations = pd.read_csv(
        PROJECT_ROOT / "output/final_annotation_csv/final_annotations.csv",
        dtype={"id": str},
    )
    news = pd.read_csv(PROJECT_ROOT / "data/final_news.csv", dtype={"id": str})
    news = news.rename(columns={
        "Source": "outlet",
        "search_country": "country",
        "Political Bias": "political_bias",
    })
    # Same month definition as get_distribution.py.
    news["month"] = (
        pd.to_datetime(news["published_at"], errors="coerce")
        .dt.to_period("M")
        .astype("string")
    )

    data = annotations.merge(
        news[["id", "outlet", "country", "political_bias", "month"]],
        on="id",
        how="left",
        validate="one_to_one",
    )
    if data["outlet"].isna().any():
        raise ValueError("Some annotated articles are missing from final_news.csv.")
    return data


def label_distribution(data, group_column, label_column, resample_column):
    """Label shares per group with bootstrap 95% CIs.

    Articles from the same outlet are related, so for country and political
    bias whole outlets are resampled together. For outlets and months, single
    articles are resampled.
    """
    random_generator = np.random.default_rng(RANDOM_SEED)
    labels = sorted(data[label_column].unique())
    rows = []

    for group, group_data in data.groupby(group_column):
        # One row per resampling unit, one column per label.
        counts = pd.crosstab(group_data[resample_column], group_data[label_column])
        counts = counts.reindex(columns=labels, fill_value=0).to_numpy()
        number_of_units = len(counts)

        bootstrap_shares = []
        for _ in range(BOOTSTRAP_SAMPLES):
            sampled_rows = random_generator.integers(
                0, number_of_units, size=number_of_units
            )
            sampled_counts = counts[sampled_rows].sum(axis=0)
            bootstrap_shares.append(sampled_counts / sampled_counts.sum())
        bootstrap_shares = np.array(bootstrap_shares)

        totals = counts.sum(axis=0)
        for index, label in enumerate(labels):
            rows.append({
                group_column: group,
                label_column: label,
                "n": totals[index],
                "group_total": totals.sum(),
                "share": totals[index] / totals.sum(),
                "ci_low": np.percentile(bootstrap_shares[:, index], 2.5),
                "ci_high": np.percentile(bootstrap_shares[:, index], 97.5),
            })
    return pd.DataFrame(rows)


def chi_square_statistic(groups, labels):
    """Chi-square statistic of the group-by-label table."""
    observed = pd.crosstab(groups, labels).to_numpy()
    expected = observed.sum(axis=1, keepdims=True) * observed.sum(axis=0) / observed.sum()
    return ((observed - expected) ** 2 / expected).sum()


def permutation_test(data, group_column, label_column, within_column):
    """Test whether the label mix differs across groups.

    Group labels are shuffled only within each value of within_column, so the
    test compares groups while holding that column constant.
    """
    random_generator = np.random.default_rng(RANDOM_SEED)
    groups = data[group_column].to_numpy()
    labels = data[label_column].to_numpy()
    within_positions = list(data.groupby(within_column).indices.values())

    observed = chi_square_statistic(groups, labels)
    at_least_as_extreme = 0
    for _ in range(PERMUTATIONS):
        shuffled = groups.copy()
        for positions in within_positions:
            shuffled[positions] = random_generator.permutation(groups[positions])
        if chi_square_statistic(shuffled, labels) >= observed:
            at_least_as_extreme += 1

    p_value = (at_least_as_extreme + 1) / (PERMUTATIONS + 1)
    return observed, p_value


def permutation_test_by_outlet(data, group_column, label_column):
    """Test whether the label mix differs across groups of outlets.

    Each outlet belongs to one country and one political bias, so group labels
    cannot be shuffled within an outlet. Instead, whole outlets are shuffled
    between groups, keeping all articles of an outlet together.
    """
    random_generator = np.random.default_rng(RANDOM_SEED)
    groups = data[group_column].to_numpy()
    labels = data[label_column].to_numpy()
    outlet_positions = list(data.groupby("outlet").indices.values())
    outlet_groups = np.array([groups[positions[0]] for positions in outlet_positions])

    observed = chi_square_statistic(groups, labels)
    at_least_as_extreme = 0
    for _ in range(PERMUTATIONS):
        shuffled = groups.copy()
        shuffled_outlet_groups = random_generator.permutation(outlet_groups)
        for positions, group in zip(outlet_positions, shuffled_outlet_groups):
            shuffled[positions] = group
        if chi_square_statistic(shuffled, labels) >= observed:
            at_least_as_extreme += 1

    p_value = (at_least_as_extreme + 1) / (PERMUTATIONS + 1)
    return observed, p_value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/comparative_analysis")
    args = parser.parse_args()

    data = load_articles()

    # Most outlets have only a few articles, so only large outlets are compared.
    outlet_counts = data["outlet"].value_counts()
    large_outlets = data[data["outlet"].isin(
        outlet_counts[outlet_counts >= MIN_ARTICLES].index
    )].reset_index(drop=True)
    bias_counts = data["political_bias"].value_counts()
    bias_groups = data[data["political_bias"].isin(
        bias_counts[bias_counts >= MIN_ARTICLES].index
    )].reset_index(drop=True)

    # Comparison name: (articles, group column, resampling unit for the CIs).
    comparisons = {
        "outlet": (large_outlets, "outlet", "id"),
        "country": (data, "country", "outlet"),
        "political_bias": (bias_groups, "political_bias", "outlet"),
        "month": (data, "month", "id"),
    }

    args.output.mkdir(parents=True, exist_ok=True)
    for name, (subset, group_column, resample_column) in comparisons.items():
        for label_column in ["topic", "sentiment"]:
            table = label_distribution(subset, group_column, label_column, resample_column)
            file_name = f"{label_column}_by_{name}.csv"
            print(f"\n{file_name}")
            print(table.to_string(index=False, float_format="{:.3f}".format))
            table.to_csv(args.output / file_name, index=False,
                         encoding="utf-8-sig", float_format="%.4f")

    rows = []
    for label_column in ["topic", "sentiment"]:
        tests = [
            ("outlet", "shuffled within month",
             permutation_test(large_outlets, "outlet", label_column, "month")),
            ("country", "whole outlets shuffled",
             permutation_test_by_outlet(data, "country", label_column)),
            ("political_bias", "whole outlets shuffled",
             permutation_test_by_outlet(bias_groups, "political_bias", label_column)),
            ("month", "shuffled within outlet",
             permutation_test(data, "month", label_column, "outlet")),
        ]
        for comparison, method, (statistic, p_value) in tests:
            print(f"\nPermutation test of {label_column} mix across {comparison} "
                  f"({method}, {PERMUTATIONS} permutations): "
                  f"chi-square = {statistic:.2f}, p = {p_value:.4f}")
            rows.append({
                "test": f"{label_column} mix across {comparison}, {method}",
                "chi_square": statistic,
                "permutations": PERMUTATIONS,
                "p_value": p_value,
            })
    pd.DataFrame(rows).to_csv(args.output / "permutation_tests.csv", index=False,
                              encoding="utf-8-sig", float_format="%.4f")
    print(f"Saved results to {args.output}")


if __name__ == "__main__":
    main()
