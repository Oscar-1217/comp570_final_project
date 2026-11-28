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
    parser.add_argument("-i",
                        "--input_file",
                        default=PROJECT_ROOT / "data/final_news.csv",
                        help="Input final news CSV file")
    parser.add_argument("-o",
                        "--output_file",
                        type=Path,
                        default=PROJECT_ROOT / "output/open_coding/open_coding.xlsx",
                        help="Output open coding XLSX file")
    args = parser.parse_args()
    output_xlsx = args.output_file.with_suffix(".xlsx")
    if output_xlsx.exists():
        parser.error(f"Output already exists: {output_xlsx}. Choose another output file.")

    news = pd.read_csv(args.input_file, dtype={"id": str})

    seed = 570
    final_news = proportional_sample(news, seed=seed, target_size=200)

    # Add blank columns for coding.
    for column in ["open_code", "topic", "sentiment"]:
        final_news[column] = ""

    final_news = final_news[
        ["id", "title", "description", "open_code", "topic", "sentiment"]
    ]

    output_xlsx.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        final_news.to_excel(writer, index=False, sheet_name="Open Coding",
                            freeze_panes=(1, 0))
        add_annotation_dropdowns(writer.sheets["Open Coding"])

    print("==================Open Coding Dataset==================")
    print(f"Final open coding articles: {len(final_news)}")
    print(f"XLSX output: {output_xlsx}")

if __name__ == "__main__":
    main()
