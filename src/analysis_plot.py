"""Report figures drawn from the existing comparative-analysis tables."""

import numpy as np
import pandas as pd

from src.plot_style import (
    plt, WIDTH, PAPER_STYLE, TOPICS, TOPIC_IDS, TOPIC_COLORS, TOPIC_MARKERS,
    SENTIMENTS, SENTIMENT_COLORS, OUTLET_NAMES, COUNTRIES, save_figure,
)
from matplotlib.ticker import PercentFormatter


def load_distribution(input_dir, label, group):
    """Read proportions and CIs without recomputing the statistical analysis."""
    path = input_dir / f"{label}_by_{group}.csv"
    data = pd.read_csv(path)
    required = {label, group, "n", "group_total", "share", "ci_low", "ci_high"}
    if not required.issubset(data.columns) or data.empty:
        raise ValueError(f"{path}: empty table or missing distribution columns")
    if data.duplicated([group, label]).any():
        raise ValueError(f"{path}: duplicate group-label pairs")
    values = data[["share", "ci_low", "ci_high"]]
    if values.isna().any().any() or not values.ge(0).all().all() or not values.le(1).all().all():
        raise ValueError(f"{path}: proportions must be between 0 and 1")
    if data["ci_low"].gt(data["ci_high"]).any():
        raise ValueError(f"{path}: reversed confidence interval")
    if data.groupby(group)["group_total"].nunique().gt(1).any():
        raise ValueError(f"{path}: inconsistent group totals")
    if not np.allclose(data.groupby(group)["share"].sum(), 1, atol=0.001):
        raise ValueError(f"{path}: shares do not sum to 1 within groups")
    labels = TOPICS if label == "topic" else SENTIMENTS
    if set(data[label]) != set(labels):
        raise ValueError(f"{path}: unexpected or missing {label} labels")
    if data.pivot(index=group, columns=label, values="share").isna().any().any():
        raise ValueError(f"{path}: incomplete distribution")
    return data


def group_labels(group, groups):
    """Abbreviate display labels without changing data or grouping."""
    if group == "outlet":
        return [OUTLET_NAMES.get(name, name) for name in groups]
    if group == "month":
        return [pd.Period(name).strftime("%b") for name in groups]
    return [COUNTRIES.get(name, name) for name in groups]


def plot_outlet_distribution(data, label):
    """Draw an annotated heatmap or 100% bars at single-column size."""
    totals = data.groupby("outlet")["group_total"].first().sort_values(
        ascending=False, kind="stable"
    )
    labels = TOPICS if label == "topic" else SENTIMENTS
    matrix = data.pivot(index="outlet", columns=label, values="share").loc[
        totals.index, labels
    ]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.8 if label == "topic" else 3.05))
    fig.subplots_adjust(left=0.32, right=0.94, bottom=0.27, top=0.98)
    positions = np.arange(len(totals))
    ax.set_yticks(positions, group_labels("outlet", totals.index))
    if label == "topic":
        maximum = 0.4 if matrix.to_numpy().max() <= 0.4 else 1.0
        # QuadMesh keeps every heatmap cell vector-based in the PDF.
        image = ax.pcolormesh(matrix.to_numpy(), cmap="Blues", vmin=0, vmax=maximum,
                              rasterized=False)
        ax.set_xticks(np.arange(len(TOPICS)) + 0.5, TOPIC_IDS)
        ax.set_yticks(positions + 0.5, group_labels("outlet", totals.index))
        ax.set_ylim(len(totals), 0)
        ax.tick_params(length=0)
        for row, column in np.ndindex(matrix.shape):
            value = matrix.iloc[row, column]
            ax.text(column + 0.5, row + 0.5, f"{value:.0%}", ha="center", va="center",
                    color="white" if value / maximum > 0.55 else "#172B3A", fontsize=8)
        colorbar = fig.colorbar(image, cax=fig.add_axes([0.34, 0.115, 0.60, 0.035]),
                                orientation="horizontal")
        colorbar.set_ticks(np.linspace(0, maximum, 5))
        colorbar.ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        colorbar.solids.set_rasterized(False)
    else:
        left = np.zeros(len(totals))
        for category, color in zip(SENTIMENTS, SENTIMENT_COLORS):
            values = matrix[category].to_numpy()
            ax.barh(positions, values, left=left, color=color, label=category, height=0.55)
            for row, value in enumerate(values):
                if value >= 0.15:
                    ax.text(left[row] + value / 2, row, f"{value:.0%}",
                            ha="center", va="center", color="white", fontsize=8)
                elif value > 0:
                    # Put narrow-segment labels in the gap below each bar.
                    ax.text(0.01 if category == "Negative" else 0.99, row + 0.48,
                            f"{value:.0%}", ha="left" if category == "Negative" else "right",
                            va="center", color="#172B3A", fontsize=8)
            left += values
        ax.set_xlim(0, 1)
        ax.set_ylim(len(totals) - 0.1, -0.5)
        ax.set_xticks(np.linspace(0, 1, 5))
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.set_xlabel("Share of articles")
        ax.spines[["top", "right"]].set_visible(False)
        fig.legend(*ax.get_legend_handles_labels(), ncol=3, loc="lower center",
                   bbox_to_anchor=(0.5, 0.005), frameon=False, handlelength=1,
                   columnspacing=0.9, handletextpad=0.4)
    return fig


def plot_monthly_distribution(data, label):
    """Plot all original monthly proportions with abbreviated month labels."""
    months = sorted(data["month"].unique())
    positions = np.arange(len(months))
    matrix = data.pivot(index="month", columns=label, values="share").loc[months]
    if label == "topic":
        labels, names, colors, markers = TOPICS, TOPIC_IDS, TOPIC_COLORS, TOPIC_MARKERS
    else:
        labels, names = SENTIMENTS, SENTIMENTS
        colors, markers = SENTIMENT_COLORS, ["o", "s", "^"]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.45))
    fig.subplots_adjust(left=0.16, right=0.98, bottom=0.22,
                        top=0.78 if label == "topic" else 0.84)
    for category, name, color, marker in zip(labels, names, colors, markers):
        ax.plot(positions, matrix[category], label=name, color=color,
                marker=marker, markersize=3, linewidth=0.9)
    maximum = 0.7 if label == "topic" and matrix.to_numpy().max() <= 0.7 else 1.0
    ax.set_ylim(0, maximum)
    ax.set_yticks(np.arange(0, 0.71, 0.1) if maximum == 0.7 else np.linspace(0, 1, 6))
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.set_ylabel("Share of articles")
    ax.set_xticks(positions, group_labels("month", months), rotation=45, ha="right")
    ax.set_xlim(-0.25, len(months) - 0.75)
    ax.grid(axis="y", alpha=0.2, linewidth=0.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.legend(*ax.get_legend_handles_labels(), ncol=3, loc="upper center",
               bbox_to_anchor=(0.55, 1), frameon=False, handlelength=1.5,
               columnspacing=1, handletextpad=0.4)
    return fig


def plot_share_intervals(data, label, group):
    """Compact appendix facets showing the existing bootstrap confidence intervals."""
    labels = TOPICS if label == "topic" else SENTIMENTS
    names = TOPIC_IDS if label == "topic" else SENTIMENTS
    colors = TOPIC_COLORS if label == "topic" else SENTIMENT_COLORS
    if group == "outlet":
        groups = data.groupby(group)["group_total"].first().sort_values(
            ascending=False, kind="stable"
        ).index.tolist()
    else:
        groups = sorted(data[group].unique())
    columns = 2 if label == "topic" else 1
    rows = (len(labels) + columns - 1) // columns
    panel_height = max(0.75, 0.16 * len(groups) + 0.35)
    fig, axes = plt.subplots(rows, columns, figsize=(WIDTH, panel_height * rows + 0.35),
                             sharex=True, sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.32, right=0.94, bottom=0.22 / fig.get_figheight(),
                        top=1 - 0.22 / fig.get_figheight(), hspace=0.4, wspace=0.4)
    positions = np.arange(len(groups))
    for ax, category, name, color in zip(axes.flat, labels, names, colors):
        subset = data[data[label] == category].set_index(group).loc[groups]
        ax.hlines(positions, subset.ci_low, subset.ci_high, color=color, linewidth=0.8)
        point = ax.scatter(subset.share, positions, color=color, s=8, zorder=3)
        ax.set_yticks(positions, group_labels(group, groups))
        ax.set_ylim(len(groups) - 0.5, -0.9)
        ax.set_xlim(0, 1)
        ax.set_xticks([0, 1] if columns == 2 else [0, 0.5, 1])
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.legend([point], [name], loc="lower right", bbox_to_anchor=(1, 1),
                  frameon=False, handlelength=0.5, borderpad=0, handletextpad=0.3)
        ax.grid(axis="x", alpha=0.2, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    return fig


def generate_analysis_plots(input_dir, output_dir, supplementary=False):
    """Save four main figures and optionally eight appendix interval figures."""
    paths = []
    with plt.rc_context(PAPER_STYLE):
        for group, label, name, plot in (
            ("outlet", "topic", "figure_2a_topic_by_outlet", plot_outlet_distribution),
            ("outlet", "sentiment", "figure_2b_sentiment_by_outlet", plot_outlet_distribution),
            ("month", "topic", "figure_3a_topic_by_month", plot_monthly_distribution),
            ("month", "sentiment", "figure_3b_sentiment_by_month", plot_monthly_distribution),
        ):
            data = load_distribution(input_dir, label, group)
            figure = plot(data, label)
            paths.extend(save_figure(figure, output_dir, name))
        if supplementary:
            for group in ("country", "political_bias", "outlet", "month"):
                for label in ("topic", "sentiment"):
                    data = load_distribution(input_dir, label, group)
                    figure = plot_share_intervals(data, label, group)
                    paths.extend(save_figure(figure, output_dir / "appendix",
                                             f"{label}_by_{group}_intervals"))
    return paths
