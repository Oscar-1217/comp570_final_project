import csv
import math
import random
from collections import Counter
from pathlib import Path



PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT / "output" / "final_annotation_csv"
OUTPUT = PROJECT / "output" / "double_annotation_agreement"
RESAMPLES = 5000
SEED = 0


def read_annotations(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"id", "title", "description", "topic", "sentiment"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: missing columns {required - set(reader.fieldnames or [])}")
        rows = {}
        for line, row in enumerate(reader, 2):
            for field in required:
                row[field] = (row[field] or "").strip()
                if not row[field]:
                    raise ValueError(f"{path}:{line}: empty {field}")
            if row["id"] in rows:
                raise ValueError(f"{path}:{line}: duplicate id {row['id']}")
            rows[row["id"]] = row
        if not rows:
            raise ValueError(f"{path}: no annotations")
        return rows


def merge_annotations(first, second):
    if first.keys() != second.keys():
        raise ValueError(f"Article IDs differ: only in annotator 1: {sorted(first.keys() - second.keys())}; "
                         f"only in annotator 2: {sorted(second.keys() - first.keys())}")
    merged = []
    for article_id, a in first.items():
        b = second[article_id]
        for field in ("title", "description"):
            if a[field] != b[field]:
                raise ValueError(f"Article {article_id}: {field} differs between files")
        merged.append({"id": article_id, "title": a["title"], "description": a["description"],
                       "topic_1": a["topic"], "topic_2": b["topic"],
                       "sentiment_1": a["sentiment"], "sentiment_2": b["sentiment"]})
    return merged


def metrics(pairs):
    """Return percent agreement, Cohen's kappa, and nominal alpha."""
    n = len(pairs)
    if not n:
        return (math.nan,) * 3
    counts1 = Counter(a for a, _ in pairs)
    counts2 = Counter(b for _, b in pairs)
    observed = sum(a == b for a, b in pairs) / n
    expected = sum(counts1[k] * counts2[k] for k in counts1) / (n * n)
    kappa = (observed - expected) / (1 - expected) if expected < 1 else math.nan
    pooled = counts1 + counts2
    total = 2 * n
    expected_disagreement = 1 - sum(c * (c - 1) for c in pooled.values()) / (total * (total - 1))
    alpha = 1 - (1 - observed) / expected_disagreement if expected_disagreement > 0 else math.nan
    return observed * 100, kappa, alpha


def percentile(values, fraction):
    position = (len(values) - 1) * fraction
    lower = int(position)
    upper = min(lower + 1, len(values) - 1)
    return values[lower] + (values[upper] - values[lower]) * (position - lower)


def result(coding, scope, topic, pairs, rng, sentiment="ALL_SENTIMENTS"):
    raw, kappa, alpha = metrics(pairs)
    samples = []
    if pairs:
        for _ in range(RESAMPLES):
            sample = [pairs[rng.randrange(len(pairs))] for _ in pairs]
            value = metrics(sample)[2]
            if not math.isnan(value):
                samples.append(value)
    samples.sort()
    # Undefined bootstrap values are omitted; disclose how many remain.
    low = percentile(samples, .025) if samples else math.nan
    high = percentile(samples, .975) if samples else math.nan
    return {"coding": coding, "scope": scope, "topic": topic, "sentiment": sentiment, "n_articles": len(pairs),
            "raw_percentage_agreement": raw, "cohens_kappa": kappa,
            "krippendorffs_alpha": alpha, "alpha_ci_95_lower": low, "alpha_ci_95_upper": high,
            "bootstrap_resamples": RESAMPLES, "bootstrap_valid_resamples": len(samples),
            "resampling_unit": "article id (paired annotations)",
            "resampling_reason": "Preserves both annotators' labels for each sampled article."}


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    first = read_annotations(INPUT / "double_annotation_annotator_1.csv")
    second = read_annotations(INPUT / "double_annotation_annotator_2.csv")
    merged = merge_annotations(first, second)
    topics = sorted({row[f"topic_{i}"] for row in merged for i in (1, 2)})
    rng = random.Random(SEED)
    results = []
    for coding in ("topic", "sentiment"):
        pairs = [(row[f"{coding}_1"], row[f"{coding}_2"]) for row in merged]
        results.append(result(coding, "overall", "ALL_TOPICS", pairs, rng))
        for topic in topics:
            if coding == "topic":
                pairs = [(row["topic_1"] == topic, row["topic_2"] == topic) for row in merged]
                scope = "per_topic_one_vs_rest"
            else:
                pairs = [(row["sentiment_1"], row["sentiment_2"]) for row in merged
                         if row["topic_1"] == topic and row["topic_2"] == topic]
                scope = "per_topic_both_annotators_agree"
            results.append(result(coding, scope, topic, pairs, rng))
    for sentiment in ("Positive", "Negative", "Neutral"):
        pairs = [(row["sentiment_1"].casefold() == sentiment.casefold(),
                  row["sentiment_2"].casefold() == sentiment.casefold()) for row in merged]
        results.append(result("sentiment", "per_sentiment_one_vs_rest", "ALL_TOPICS",
                              pairs, rng, sentiment))
    OUTPUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUTPUT / "merged_annotations.csv", merged)
    write_csv(OUTPUT / "agreement_metrics.csv", results)
    print(f"Saved {len(merged)} paired articles and {len(results)} metric rows to {OUTPUT}")
    print("Alpha 95% percentile intervals use 5,000 paired-article bootstrap resamples; "
          "undefined samples are excluded. NaN means the statistic is undefined.")
    for row in results:
        print(f"{row['coding']:9} {row['scope']:35} {row['topic']:45} "
              f"{row['sentiment']:14} n={row['n_articles']:3} "
              f"agreement={row['raw_percentage_agreement']:.1f}% kappa={row['cohens_kappa']:.3f} "
              f"alpha={row['krippendorffs_alpha']:.3f} "
              f"CI=[{row['alpha_ci_95_lower']:.3f}, {row['alpha_ci_95_upper']:.3f}] "
              f"valid={row['bootstrap_valid_resamples']}/{RESAMPLES}")


if __name__ == "__main__":
    main()
