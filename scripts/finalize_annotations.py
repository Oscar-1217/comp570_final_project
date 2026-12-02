"""Combine open coding, adjudicated double annotations, and single annotations."""

import argparse
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FINAL_COLUMNS = ["id", "title", "description", "topic", "sentiment"]


def merge_annotations(input_dir, double_file, output_file):
    """Apply every adjudication by id and save one topic and sentiment per article."""
    double = pd.read_csv(double_file, dtype={"id": str})
    decisions = pd.read_csv(input_dir / "disagreements_adjudicated.csv", dtype={"id": str})
    open_coding = pd.read_csv(input_dir / "open_coding.csv", dtype={"id": str})
    single = pd.read_csv(input_dir / "single_annotation_completed.csv", dtype={"id": str})

    # Start with annotator 1's labels, then replace disagreements with decisions.
    double["topic"] = double["topic_1"]
    double["sentiment"] = double["sentiment_1"]
    for _, row in decisions.iterrows():
        double.loc[double["id"] == row["id"], "topic"] = row["topic_final"]
        double.loc[double["id"] == row["id"], "sentiment"] = row["sentiment_final"]

    # Keep the same five columns from each annotation set.
    merged = pd.concat([
        double[FINAL_COLUMNS],
        open_coding[FINAL_COLUMNS],
        single[FINAL_COLUMNS],
    ], ignore_index=True)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(output_file, index=False, encoding="utf-8-sig")
    return len(merged)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path,
                        default=PROJECT_ROOT / "output/final_annotation_csv")
    parser.add_argument("--double", type=Path,
                        default=PROJECT_ROOT / "output/double_annotation_agreement/merged_annotations.csv")
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/final_annotation_csv/final_annotations.csv")
    args = parser.parse_args()
    try:
        count = merge_annotations(args.input, args.double, args.output)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Saved {count} final annotations to {args.output}")


if __name__ == "__main__":
    main()
