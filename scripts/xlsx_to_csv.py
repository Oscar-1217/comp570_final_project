import argparse
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.annotation import TOPICS, SENTIMENTS


def xlsx_to_csv(input_file, output_file):
    """Validate the first worksheet and export completed annotations."""
    output_file = Path(output_file)
    if output_file.suffix.lower() != ".csv":
        raise ValueError("Output file must end with .csv")
    if output_file.exists():
        raise ValueError(f"Output already exists: {output_file}")

    data = pd.read_excel(input_file, dtype=str, keep_default_na=False)
    adjudication = any(column in data.columns for column in ("topic_final", "sentiment_final"))
    label_columns = (
        {"topic_1": TOPICS, "topic_2": TOPICS,
         "sentiment_1": SENTIMENTS, "sentiment_2": SENTIMENTS,
         "topic_final": TOPICS, "sentiment_final": SENTIMENTS}
        if adjudication else {"topic": TOPICS, "sentiment": SENTIMENTS}
    )
    required = ["id", "title", "description", *label_columns]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")
    if data.empty:
        raise ValueError("The worksheet has no articles.")

    for column in data.columns:
        empty = data[column].str.strip().eq("")
        if empty.any():
            row = data.index[empty][0] + 2
            raise ValueError(f"Excel row {row}, column '{column}': cell is empty.")

    for column, labels in label_columns.items():
        invalid = ~data[column].isin(labels)
        if invalid.any():
            index = data.index[invalid][0]
            raise ValueError(
                f"Excel row {index + 2}, column '{column}': "
                f"invalid label {data.loc[index, column]!r}. "
                f"Allowed: {', '.join(labels)}"
            )

    output_file.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"Saved {len(data)} articles: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="Validate annotation XLSX and export CSV.")
    parser.add_argument("-i", "--input_file", type=Path, required=True)
    parser.add_argument("-o", "--output_file", type=Path,
                        help="Default: output/final_annotation_csv/<input filename>.csv")
    args = parser.parse_args()
    output_file = args.output_file or (
        PROJECT_ROOT / "output/final_annotation_csv" / args.input_file.with_suffix(".csv").name
    )
    try:
        xlsx_to_csv(args.input_file, output_file)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
