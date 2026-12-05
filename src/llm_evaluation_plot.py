"""Publication-size confusion matrix from saved sentiment evaluation counts."""

import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter

from src.plot_style import plt, WIDTH, PAPER_STYLE, SENTIMENTS, save_figure


def load_confusion_matrix(path):
    """Validate all three classes and keep the shared sentiment display order."""
    data = pd.read_csv(path, index_col="human_label")
    if (data.index.has_duplicates or set(data.index) != set(SENTIMENTS)
            or set(data.columns) != set(SENTIMENTS)):
        raise ValueError(f"{path}: expected one row and column for each sentiment")
    counts = data.loc[SENTIMENTS, SENTIMENTS].to_numpy(dtype=float)
    if (not np.isfinite(counts).all() or (counts < 0).any()
            or not np.equal(counts, np.floor(counts)).all() or counts.sum() == 0):
        raise ValueError(f"{path}: expected nonnegative integer counts with a positive total")
    return counts.astype(int)


def plot_confusion_matrix(counts):
    """Annotate counts and row percentages; colors represent row proportions."""
    totals = counts.sum(axis=1, keepdims=True)
    shares = np.divide(counts, totals, out=np.zeros_like(counts, dtype=float), where=totals > 0)
    fig, ax = plt.subplots(figsize=(WIDTH, 2.7))
    fig.subplots_adjust(left=0.24, right=0.85, bottom=0.19, top=0.98)
    mesh = ax.pcolormesh(shares, cmap="Blues", vmin=0, vmax=1, rasterized=False)
    positions = np.arange(len(SENTIMENTS)) + 0.5
    ax.set_xticks(positions, SENTIMENTS)
    ax.set_yticks(positions, SENTIMENTS)
    ax.set_ylim(len(SENTIMENTS), 0)
    ax.set_aspect("equal")
    ax.tick_params(length=0)
    ax.set_xlabel("LLM prediction")
    ax.set_ylabel("Human label")
    for row, column in np.ndindex(counts.shape):
        percentage = f"{shares[row, column]:.1%}" if totals[row, 0] else "N/A"
        ax.text(column + 0.5, row + 0.5, f"{counts[row, column]}\n({percentage})",
                ha="center", va="center", fontsize=8.5,
                color="white" if shares[row, column] > 0.55 else "#172B3A")
    colorbar = fig.colorbar(mesh, ax=ax, fraction=0.045, pad=0.035)
    colorbar.set_ticks([0, 0.5, 1])
    colorbar.ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    colorbar.solids.set_rasterized(False)
    return fig


def generate_evaluation_plot(input_path, output_dir):
    """Export a vector PDF and PNG preview without rerunning evaluation."""
    counts = load_confusion_matrix(input_path)
    with plt.rc_context(PAPER_STYLE):
        figure = plot_confusion_matrix(counts)
        return save_figure(figure, output_dir, "llm_sentiment_confusion_matrix")
