"""Show disagreements between two independent annotators in separate topic and sentiment figures."""

import numpy as np
import pandas as pd
from matplotlib.ticker import MaxNLocator

from src.plot_style import (
    plt, WIDTH, PAPER_STYLE, TOPICS as TOPIC_NAMES, TOPIC_IDS, SENTIMENTS, save_figure,
)


TOPICS = dict(zip(TOPIC_IDS, TOPIC_NAMES))


def load_annotations(path):
    """Read original paired labels, without adjudicated replacements."""
    data = pd.read_csv(path)
    required = {"id", "topic_1", "topic_2", "sentiment_1", "sentiment_2"}
    if not required.issubset(data.columns) or data.empty:
        raise ValueError(f"{path}: empty table or missing paired-label columns")
    if data[list(required)].isna().any().any() or data["id"].duplicated().any():
        raise ValueError(f"{path}: missing values or duplicate article IDs")
    for coding, labels in (("topic", TOPICS.values()), ("sentiment", SENTIMENTS)):
        for annotator in (1, 2):
            if not data[f"{coding}_{annotator}"].isin(labels).all():
                raise ValueError(f"{path}: unexpected {coding} labels")
    return data


def disagreement_matrix(data, coding):
    """Mask the diagonal without changing the underlying paired counts."""
    labels = list(TOPICS.values()) if coding == "topic" else SENTIMENTS
    table = pd.crosstab(data[f"{coding}_1"], data[f"{coding}_2"])
    counts = table.reindex(index=labels, columns=labels, fill_value=0).to_numpy()
    return np.ma.array(counts, mask=np.eye(len(labels), dtype=bool))


def plot_disagreements(data, coding, maximum=None):
    """Draw a compact vector heatmap with a shared disagreement count scale."""
    names = list(TOPICS) if coding == "topic" else SENTIMENTS
    matrix = disagreement_matrix(data, coding)
    if maximum is None:
        maximum = max(1, *(int(disagreement_matrix(data, label).max())
                           for label in ("topic", "sentiment")))
    cmap = plt.get_cmap("Blues").copy()
    cmap.set_bad("#E6E6E6")
    fig, ax = plt.subplots(figsize=(WIDTH, 2.4))
    fig.subplots_adjust(left=0.23, right=0.82, bottom=0.19, top=0.98)
    image = ax.pcolormesh(matrix, cmap=cmap, vmin=0, vmax=maximum, rasterized=False)
    positions = np.arange(len(names)) + 0.5
    ax.set_xticks(positions, names)
    ax.set_yticks(positions, names)
    ax.set_ylim(len(names), 0)
    ax.set_aspect("equal")
    ax.tick_params(length=0)
    ax.set_xlabel("Annotator 2")
    ax.set_ylabel("Annotator 1")
    for row, column in np.ndindex(matrix.shape):
        if row != column:
            count = int(matrix[row, column])
            ax.text(column + 0.5, row + 0.5, str(count), ha="center", va="center",
                    color="white" if count > maximum / 2 else "#172B3A", fontsize=8.5)
    colorbar = fig.colorbar(image, ax=ax, fraction=0.045, pad=0.035)
    colorbar.locator = MaxNLocator(integer=True, nbins=5)
    colorbar.update_ticks()
    colorbar.solids.set_rasterized(False)
    return fig


def generate_disagreement_plot(input_path, output_dir):
    """Save independent 3.3-inch heatmaps as vector PDFs and PNG previews."""
    data = load_annotations(input_path)
    maximum = max(1, *(int(disagreement_matrix(data, coding).max())
                       for coding in ("topic", "sentiment")))
    paths = []
    with plt.rc_context(PAPER_STYLE):
        for number, coding in enumerate(("topic", "sentiment"), 1):
            figure = plot_disagreements(data, coding, maximum)
            paths.extend(save_figure(figure, output_dir,
                                     f"figure_{number}_{coding}_disagreements"))
    return paths
