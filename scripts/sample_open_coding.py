import argparse
import sys
from pathlib import Path

import pandas as pd

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.sample import proportional_sample

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i",
                        "--input_file",
                        default="./data/final_news.csv",
                        help="Input final news CSV file")
    parser.add_argument("-o",
                        "--output_file",
                        default="./output/open_coding/open_coding.csv",
                        help="Output open coding CSV file (also saves an XLSX alongside it)")
    args = parser.parse_args()
    final_csv = args.input_file

    news = pd.read_csv(final_csv)

    
    seed = 570
    final_news = proportional_sample(news, seed=seed, target_size=200)

    # Add blank columns for manual annotation in both output formats.
    for column in ["open_code", "topic", "sentiment"]:
        final_news[column] = ""

    final_news = final_news[
        ["id", "title", "description", "open_code", "topic", "sentiment"]
    ]

    output_csv = Path(args.output_file)
    output_xlsx = output_csv.with_suffix(".xlsx")
    output_csv.parent.mkdir(parents=True, exist_ok=True)

    final_news.to_csv(
        output_csv,
        index=False,
        encoding="utf-8-sig"
    )
    
    final_news.to_excel(
        output_xlsx,
        index=False,
        engine="openpyxl",
        sheet_name="Open Coding",
        freeze_panes=(1, 0),
    )

    print("==================Open Coding Dataset==================")
    print(f"Final open coding articles: {len(final_news)}")
    print(f"CSV output: {output_csv}")
    print(f"XLSX output: {output_xlsx}")

if __name__ == "__main__":
    main()
