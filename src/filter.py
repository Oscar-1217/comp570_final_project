import pandas as pd
import re
def remove_duplicate(news):
    # Convert publication date to datetime
    news["published_at"] = pd.to_datetime(
        news["published_at"],
        errors="coerce",
        utc=True
    )

    # Sort by publication date (earliest first)
    news = news.sort_values(
        by="published_at",
        ascending=True
    )

    # Normalize title and content
    news["normalized_title"] = (
        news["title"]
        .fillna("")
        .str.strip()
        .str.lower()
    )

    news["normalized_content"] = (
        news["content"]
        .fillna("")
        .str.strip()
        .str.lower()
    )

    # Remove duplicates by title
    unique_news = news.drop_duplicates(
        subset="normalized_title",
        keep="first"
    )

    # Remove duplicates by content
    unique_news = unique_news.drop_duplicates(
        subset="normalized_content",
        keep="first"
    )

    # Remove temporary columns
    unique_news = unique_news.drop(
        columns=["normalized_title", "normalized_content"]
    )

    return unique_news


def filter_news(news, credibility, factual_reporting):
    # Keep articles with an MBFC factual score >= threshold
    filtered = news[
        news["Factual Reporting"].notna() &
        (news["Factual Reporting"] == factual_reporting) & 
        news["Credibility"].notna() & 
        (news["Credibility"] == credibility)
    ].copy()

    return filtered

def normalize_url(url):
    url = str(url).strip().lower()

    # Remove protocol
    url = re.sub(r"^https?://", "", url)

    # Remove www prefix
    url = re.sub(r"^www\.", "", url)

    # Remove common trailing slashes
    url = url.rstrip("/")

    return url