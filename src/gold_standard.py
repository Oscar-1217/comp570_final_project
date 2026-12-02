import pandas as pd

from src.annotation import TOPICS, SENTIMENTS

ARTICLE_COLUMNS = ["id", "title", "description"]
NEWS_COLUMNS = [
    "id", "search_country", "title", "description", "published_at", "source_id",
    "Source", "Bias", "Factual Reporting", "Credibility", "Political Bias",
]
PAIRED_LABELS = ["topic_1", "topic_2", "sentiment_1", "sentiment_2"]


def read_annotations(path, columns, allow_empty=False):
    """Read string IDs and validate required fields and codebook labels."""
    data = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in data.columns]
    if missing:
        raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
    if data.empty and not allow_empty:
        raise ValueError(f"{path}: no articles")
    label_columns = {
        column: TOPICS if column.startswith("topic") else SENTIMENTS
        for column in columns if column.startswith(("topic", "sentiment"))
    }
    for column in [*ARTICLE_COLUMNS, *label_columns]:
        empty = data[column].str.strip().eq("")
        if empty.any():
            raise ValueError(f"{path}: row {data.index[empty][0] + 2}: empty {column}")
    for column, labels in label_columns.items():
        invalid = ~data[column].isin(labels)
        if invalid.any():
            index = data.index[invalid][0]
            raise ValueError(f"{path}: ID {data.at[index, 'id']}: "
                             f"invalid {column}: {data.at[index, column]!r}")
    duplicate = data["id"].duplicated()
    if duplicate.any():
        raise ValueError(f"{path}: duplicate ID {data.loc[duplicate, 'id'].iloc[0]}")
    return data[columns].set_index("id")


def check_matches(data, reference, columns, source):
    """Check that source records still refer to the same articles and labels."""
    unknown = data.index.difference(reference.index)
    if len(unknown):
        raise ValueError(f"{source}: unknown article IDs: {unknown.tolist()}")
    for column in columns:
        mismatch = data[column].ne(reference.loc[data.index, column])
        if mismatch.any():
            raise ValueError(f"{source}: ID {data.index[mismatch][0]}: {column} differs")


def resolve_double_annotations(merged, adjudicated, source):
    """Use shared labels for agreements and final labels for disagreements."""
    disagreement = merged.topic_1.ne(merged.topic_2) | merged.sentiment_1.ne(merged.sentiment_2)
    expected = merged.index[disagreement]
    missing = expected.difference(adjudicated.index)
    extra = adjudicated.index.difference(expected)
    if len(missing) or len(extra):
        raise ValueError(f"{source}: adjudication IDs must match disagreements; "
                         f"missing: {missing.tolist()}; extra: {extra.tolist()}")
    check_matches(adjudicated, merged, ["title", "description", *PAIRED_LABELS], source)

    double = merged[["topic_1", "sentiment_1"]].rename(
        columns={"topic_1": "topic", "sentiment_1": "sentiment"}
    ).copy()
    for column in ("topic", "sentiment"):
        double.loc[adjudicated.index, column] = adjudicated[f"{column}_final"]
    return double


def build_gold_standard(news_file, open_coding_file, merged_file, adjudicated_file, single_file):
    """Return validated annotations joined to news metadata in news order."""
    news = read_annotations(news_file, NEWS_COLUMNS)
    columns = ARTICLE_COLUMNS + ["topic", "sentiment"]
    open_coding = read_annotations(open_coding_file, columns)
    single = read_annotations(single_file, columns)
    merged = read_annotations(merged_file, ARTICLE_COLUMNS + PAIRED_LABELS)
    adjudicated = read_annotations(
        adjudicated_file,
        ARTICLE_COLUMNS + PAIRED_LABELS + ["topic_final", "sentiment_final"],
        allow_empty=True,
    )
    for data, source in [(open_coding, open_coding_file), (single, single_file),
                         (merged, merged_file)]:
        check_matches(data, news, ["title", "description"], source)

    double = resolve_double_annotations(merged, adjudicated, adjudicated_file)
    parts = {"open_coding": open_coding, "double_annotation": double,
             "single_annotation": single}
    labels = pd.concat([
        data[["topic", "sentiment"]].assign(annotation_source=source)
        for source, data in parts.items()
    ])
    duplicate = labels.index.duplicated()
    if duplicate.any():
        raise ValueError(f"Article appears in multiple annotation groups: {labels.index[duplicate][0]}")
    missing = news.index.difference(labels.index)
    extra = labels.index.difference(news.index)
    if len(missing) or len(extra):
        raise ValueError(f"Annotation IDs must match news IDs; "
                         f"missing: {missing.tolist()}; extra: {extra.tolist()}")

    return news.join(labels, validate="one_to_one").reset_index()
