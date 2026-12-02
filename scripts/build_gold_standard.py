import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.gold_standard import build_gold_standard


def main():
    parser = argparse.ArgumentParser(description="Build gold-standard annotations with news metadata.")
    parser.add_argument("-o", "--output_file", type=Path,
                        default=PROJECT_ROOT / "output/gold_standard.csv")
    args = parser.parse_args()
    output = args.output_file
    annotations = PROJECT_ROOT / "output/final_annotation_csv"
    try:
        if output.suffix.lower() != ".csv":
            raise ValueError("Output file must end with .csv")
        if output.exists():
            raise ValueError(f"Output already exists: {output}")
        gold = build_gold_standard(
            news_file=PROJECT_ROOT / "data/final_news.csv",
            open_coding_file=annotations / "open_coding.csv",
            merged_file=PROJECT_ROOT / "output/double_annotation_agreement/merged_annotations.csv",
            adjudicated_file=annotations / "disagreements_adjudicated.csv",
            single_file=annotations / "single_annotation_completed.csv",
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        gold.to_csv(output, index=False, encoding="utf-8-sig", mode="x")
    except (ValueError, OSError) as error:
        parser.error(str(error))

    for source, count in gold["annotation_source"].value_counts(sort=False).items():
        print(f"{source}: {count} articles")
    print(f"Saved {len(gold)} gold-standard articles: {output}")


if __name__ == "__main__":
    main()
