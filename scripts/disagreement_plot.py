"""Generate separate figures for topic and sentiment annotation disagreements."""

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.disagreement_plot import generate_disagreement_plot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PROJECT_ROOT /
                        "output/double_annotation_agreement/merged_annotations.csv")
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/disagreement_plot")
    args = parser.parse_args()
    for path in generate_disagreement_plot(args.input, args.output):
        print(f"Saved {path}")


if __name__ == "__main__":
    main()
