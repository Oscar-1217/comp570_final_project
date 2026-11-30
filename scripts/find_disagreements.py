import argparse
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.annotation import TOPICS, SENTIMENTS, add_annotation_dropdowns


def find_disagreements(input_file, output_file):
    """Export articles with a topic or sentiment disagreement for adjudication."""
    output_file = Path(output_file)
    if output_file.suffix.lower() != ".xlsx":
        raise ValueError("Output file must end with .xlsx")
    if output_file.exists():
        raise ValueError(f"Output already exists: {output_file}")

    data = pd.read_csv(input_file, dtype=str, keep_default_na=False)
    labels = {"topic_1": TOPICS, "topic_2": TOPICS,
              "sentiment_1": SENTIMENTS, "sentiment_2": SENTIMENTS}
    required = ["id", "title", "description", *labels]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")
    for column in required:
        if data[column].str.strip().eq("").any():
            raise ValueError(f"Column '{column}' contains empty cells.")
    if data["id"].duplicated().any():
        raise ValueError("Duplicate article IDs in merged annotations.")
    for column, allowed in labels.items():
        if not data[column].isin(allowed).all():
            raise ValueError(f"Column '{column}' contains invalid labels.")

    disagreements = data.loc[
        data["topic_1"].ne(data["topic_2"])
        | data["sentiment_1"].ne(data["sentiment_2"]), required
    ].copy()
    disagreements["topic_final"] = ""
    disagreements["sentiment_final"] = ""
    disagreements["reason"] = ""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        disagreements.to_excel(writer, index=False, sheet_name="Disagreements",
                               freeze_panes=(1, 0))
        sheet = writer.sheets["Disagreements"]
        sheet.auto_filter.ref = sheet.dimensions
        add_annotation_dropdowns(sheet)
    print(f"Saved {len(disagreements)} disagreements: {output_file}")
    return disagreements


def main():
    parser = argparse.ArgumentParser(description="Export double-annotation disagreements to XLSX.")
    parser.add_argument("-i", "--input_file", type=Path,
                        default=PROJECT_ROOT / "output/double_annotation_agreement/merged_annotations.csv")
    parser.add_argument("-o", "--output_file", type=Path,
                        default=PROJECT_ROOT / "output/double_annotation_agreement/disagreements.xlsx")
    args = parser.parse_args()
    try:
        find_disagreements(args.input_file, args.output_file)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
