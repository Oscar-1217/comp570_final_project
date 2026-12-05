"""Shared single-column publication styling and display labels."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


WIDTH = 3.3
PAPER_STYLE = {
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.major.pad": 2,
    "ytick.major.pad": 2,
    "axes.labelpad": 3,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
    "savefig.bbox": None,
}

# IDs and assignments follow Codebook v2; only display names are abbreviated.
TOPICS = [
    "International Trade & Economic Relations",
    "Foreign Affairs & National Security",
    "Economy, Development & Environment",
    "Domestic Politics, Governance & Leadership",
    "Social Issues & Public Safety",
    "Other",
]
TOPIC_IDS = [f"T{index}" for index in range(1, 7)]
TOPIC_COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#9A6700", "#666666"]
TOPIC_MARKERS = ["o", "s", "^", "D", "v", "P"]
SENTIMENTS = ["Negative", "Neutral", "Positive"]
SENTIMENT_COLORS = ["#BD5548", "#8896A3", "#328575"]
OUTLET_NAMES = {
    "SooToday.com": "SooToday",
    "North Bay News": "North Bay",
    "The Globe and Mail (Toronto)": "Globe and Mail",
    "BNN Bloomberg": "BNN",
    "Global News": "Global",
}
COUNTRIES = {"ca": "Canada", "us": "United States"}


def save_figure(figure, output_dir, name):
    """Keep the exact 3.3-inch canvas in vector PDF and 300-dpi PNG previews."""
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    try:
        for extension in ("pdf", "png"):
            path = output_dir / f"{name}.{extension}"
            figure.savefig(path, dpi=300, bbox_inches=None)
            paths.append(path)
    finally:
        plt.close(figure)
    return paths
