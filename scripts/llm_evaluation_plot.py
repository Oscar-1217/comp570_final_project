"""Plot the saved LLM sentiment confusion matrix without making API calls."""

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.llm_evaluation_plot import generate_evaluation_plot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PROJECT_ROOT /
                        "output/llm_evaluation/llm_confusion_matrix.csv")
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/llm_evaluation_plot")
    args = parser.parse_args()
    for path in generate_evaluation_plot(args.input, args.output):
        print(f"Saved {path}")


if __name__ == "__main__":
    main()
