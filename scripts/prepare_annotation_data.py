import argparse
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.sample import proportional_sample
from src.annotation import add_annotation_dropdowns


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input_file", type=Path,
                        default=PROJECT_ROOT / "data/final_news.csv")
    parser.add_argument("--open_coding_file", type=Path,
                        default=PROJECT_ROOT / "output/open_coding/open_coding.xlsx")
    parser.add_argument("-o", "--output_dir", type=Path,
                        default=PROJECT_ROOT / "output/annotation")
    parser.add_argument("--seed", type=int, default=570)
    args = parser.parse_args()

    output_files = [args.output_dir / name for name in [
        "double_annotation_annotator_1.xlsx",
        "double_annotation_annotator_2.xlsx",
        "single_annotation.xlsx",
    ]]
    for path in output_files:
        if path.exists():
            parser.error(f"Output already exists: {path}. Choose another output directory.")

    news = pd.read_csv(args.input_file, dtype={"id": str})
    open_coding = pd.read_excel(args.open_coding_file, dtype={"id": str})
    remaining = news.loc[~news["id"].isin(open_coding["id"])].copy()

    double = proportional_sample(remaining, target_size=150, seed=args.seed)
    single = remaining.loc[~remaining["id"].isin(double["id"])]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for path, articles in zip(output_files, [double, double, single]):
        annotation = articles[["id", "title", "description"]].copy()
        annotation["topic"] = ""
        annotation["sentiment"] = ""
        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            annotation.to_excel(writer, index=False, sheet_name="Annotation",
                                freeze_panes=(1, 0))
            add_annotation_dropdowns(writer.sheets["Annotation"])
        print(f"Saved {len(annotation)} articles: {path}")

    print(f"Excluded open-coding articles: {len(news) - len(remaining)}")
    print(f"Double annotation: {len(double)}; single annotation: {len(single)}")


if __name__ == "__main__":
    main()
