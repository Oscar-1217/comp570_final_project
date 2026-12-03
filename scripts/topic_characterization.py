"""Print and export the ten highest-scoring TF-IDF words for each news topic."""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def characterize_topics(articles):
    articles = articles.copy()
    articles["text"] = articles["title"] + " " + articles["description"]

    # Treat all articles in each topic as one document.
    documents = articles.groupby("topic")["text"].apply(" ".join)
    vectorizer = TfidfVectorizer(
        stop_words="english",
        token_pattern=r"\b[a-zA-Z]{2,}\b",
        # With six topics, exclude terms present in all six topic documents.
        max_df=0.99,
        sublinear_tf=True,
    )
    scores = vectorizer.fit_transform(documents).toarray()
    words = vectorizer.get_feature_names_out()

    rows = []
    for topic, topic_scores in zip(documents.index, scores):
        top_indices = topic_scores.argsort()[::-1][:10]
        for rank, index in enumerate(top_indices, start=1):
            if topic_scores[index] == 0:
                continue
            rows.append({
                "topic": topic,
                "rank": rank,
                "word": words[index],
                "tfidf_score": topic_scores[index],
            })
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=PROJECT_ROOT / "output/topic_characterization/topic_tfidf_cleaned.csv")
    args = parser.parse_args()

    articles = pd.read_csv(
        PROJECT_ROOT / "output/gold_standard.csv"
    )
    if articles[["title", "description", "topic"]].isna().any().any():
        raise ValueError("Articles must have a title, description, and topic.")

    results = characterize_topics(articles)
    print(results.to_string(index=False, float_format="{:.4f}".format))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, encoding="utf-8-sig", float_format="%.6f")
    print(f"Saved topic TF-IDF scores to {args.output}")


if __name__ == "__main__":
    main()
