import argparse
import csv
import os

from datetime import datetime, date, time, timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv
from gnews_io import GNews


START_DATE = date(2026, 1, 1)
END_DATE = date(2026, 10, 31)

COUNTRIES = ["ca", "mx", "us"]
QUERY = "Mark Carney"

MAX_ARTICLES = 25
WINDOW_DAYS = 7
MAX_PER_WINDOW = 1000

COLUMNS = [
    "id",
    "search_country",
    "title",
    "description",
    "content",
    "url",
    "published_at",
    "lang",
    "source_id",
    "source_name",
    "source_url",
    "source_country",
]


def read_existing_csv(filepath):
    """Read existing articles and track the latest date per country."""

    articles = []
    seen_urls = set()
    latest_dates = {}

    if not filepath.exists():
        return articles, seen_urls, latest_dates

    with open(filepath, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            articles.append(row)

            if row.get("url"):
                seen_urls.add(row["url"])

            country = row.get("search_country")
            published = row.get("published_at")

            if not country or not published:
                continue

            published_date = datetime.fromisoformat(
                published.replace("Z", "+00:00")
            ).date()

            if country not in latest_dates:
                latest_dates[country] = published_date
            else:
                latest_dates[country] = max(
                    latest_dates[country],
                    published_date
                )

    return articles, seen_urls, latest_dates


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-o",
        "--output_file",
        default="./data/raw/articles.csv",
        help="Output CSV file"
    )

    args = parser.parse_args()

    # Load API key
    load_dotenv()

    api_key = os.getenv("GNEWS_API_KEY")

    if not api_key:
        raise ValueError("GNEWS_API_KEY is missing!")

    client = GNews(api_key)

    filepath = Path(args.output_file)

    # Load existing articles
    articles, seen_urls, latest_dates = read_existing_csv(filepath)

    for country in COUNTRIES:

        # Determine starting date for this country
        latest = latest_dates.get(country)

        if latest is None:
            current_date = START_DATE
        elif latest >= END_DATE:
            print(f"{country}: Collection already completed.")
            continue
        else:
            # One-day overlap to avoid missing boundary articles
            current_date = max(
                START_DATE,
                latest - timedelta(days=1)
            )

        print(f"\nCollecting news for {country.upper()}")

        while current_date <= END_DATE:

            window_end = min(
                current_date + timedelta(days=WINDOW_DAYS - 1),
                END_DATE
            )

            start_dt = datetime.combine(
                current_date, time.min, tzinfo=timezone.utc
            )

            end_dt = datetime.combine(
                window_end, time.max, tzinfo=timezone.utc
            )

            print(f"Fetching {current_date} to {window_end}")

            # Retrieve articles in this date window
            for article in client.iter_search(
                QUERY,
                country=country,
                lang="en",
                max=MAX_ARTICLES,
                from_=start_dt,
                to=end_dt,
                sortby="publishedAt",
                limit=MAX_PER_WINDOW,
            ):

                # Avoid duplicate articles
                if article.url in seen_urls:
                    continue

                seen_urls.add(article.url)

                source = article.source

                row = {
                    "id": article.id,
                    "search_country": country,
                    "title": article.title,
                    "description": article.description,
                    "content": article.content,
                    "url": article.url,
                    "published_at": article.published_at.isoformat(),
                    "lang": article.lang,
                    "source_id": source.id,
                    "source_name": source.name,
                    "source_url": source.url,
                    "source_country": source.country,
                }

                articles.append(row)

            # Move to next date window
            current_date = window_end + timedelta(days=1)

            # Save after every window, so progress is preserved
            with open(
                filepath, "w", encoding="utf-8-sig", newline=""
            ) as f:
                writer = csv.DictWriter(f, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows(articles)

            print(f"Saved {len(articles)} unique articles.")

    print(f"\nCollection finished. Total: {len(articles)} articles.")


if __name__ == "__main__":
    main()
