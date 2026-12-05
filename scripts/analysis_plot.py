"""Generate main report and optional appendix figures from comparative-analysis CSV files."""

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(PROJECT_ROOT))

from src.analysis_plot import generate_analysis_plots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path,
                        default=PROJECT_ROOT / "output/comparative_analysis")
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/analysis_plot")
    parser.add_argument("--supplementary", action="store_true",
                        help="Also save eight confidence-interval figures in appendix/.")
    args = parser.parse_args()
    for path in generate_analysis_plots(args.input, args.output, args.supplementary):
        print(f"Saved {path}")


if __name__ == "__main__":
    main()
