# comp570_final_project

## Data Collection Process
- Using GNews API Essential (trial)
- Collection window: 2026/01/01 to 2026/10/31
- Languages: English
- Countries: Canada, Mexico, USA

store your own GNews API key in `.env`
run `python -m scripts.collect_articles -o <output_file>`

## Data Cleaning Process
- Credibility check (Meida Bias Fact Check/MBFC)
    - use RapidAPI https://rapidapi.com/hub to fetch all MBFC rating as a JSON file
    - run `python -m scripts.source_check` to get `source_credibility.csv` and `unmatched_sources.csv`
- Filtering news:
    - Remove duplicating titles and duplicating content
    - Keep news with high credibility and high factual reporting
- Sampling news
    - Proportional stratified sample grouped by month.
    - run `python -m scripts.filter_news` to get filtered and sampled news

## News Distribution
- run `python -m scripts.get_distribution` to get 
    - `source_distribution.csv`
    - `country_distribution.csv`
    - `monthly_distribution.csv`
    - `political_bias_by_source.csv`

## Annotation Data
- Run `python scripts/sample_open_coding.py` to sample 200 articles for open coding into `output/open_coding/open_coding.xlsx`.
- Run `python scripts/prepare_annotation_data.py` to exclude open-coding articles, then sample 150 for double annotation and keep the remaining 650 for single annotation.
    - Monthly proportional sampling with seed `570`.
    - Two identical double-annotation XLSX files and one single-annotation XLSX in `output/annotation/`.
- Follow [Codebook v1](docs/codebook/codebook_v1.md), using the title and description.
    - Select a full topic name and `Positive`, `Negative`, or `Neutral` from the dropdowns.
    - Annotate the two double-annotation files independently.
- Existing XLSX files are not overwritten; use `-o` to choose a new output path.

## Export Annotation CSV
- Run `python scripts/xlsx_to_csv.py -i output/annotation/single_annotation.xlsx`.
    - Repeat for each completed double-annotation file.
    - All data cells must be nonempty, and topic/sentiment must match the allowed labels.
    - CSV files are saved in `output/final_annotation_csv/` with the same filename stem.
    - Existing CSV files are not overwritten; use `-o` to choose another CSV path.

## Double-Annotation Agreement
- Export both completed double-annotation workbooks using `scripts/xlsx_to_csv.py`. The agreement script expects `output/final_annotation_csv/double_annotation_annotator_1.csv` and `double_annotation_annotator_2.csv`.
- Run `python scripts/double_annotation_agreement.py` to pair annotations by article ID and calculate agreement. Both files must contain the same IDs, titles, and descriptions, with no duplicate IDs or empty required fields.
- Results are written to `output/double_annotation_agreement/`:
    - `merged_annotations.csv` contains both annotators' topic and sentiment labels for each article.
    - `agreement_metrics.csv` contains percent agreement, Cohen's kappa, and nominal Krippendorff's alpha for topic and sentiment overall. It also reports one-vs-rest agreement for each topic and sentiment, and sentiment agreement within each topic where both annotators assigned that topic.
- Alpha has a 95% percentile confidence interval based on 5,000 bootstrap resamples of paired articles (seed `0`). Undefined bootstrap estimates are excluded, and the number of valid resamples is reported. `NaN` means a statistic is undefined.

## Final Annotations
- Run `python scripts/finalize_annotations.py` to combine open coding, double annotation, and single annotation.
    - Agreed double-annotation labels are kept; disagreements are replaced by `topic_final` and `sentiment_final` from `disagreements_adjudicated.csv`, matched by `id`.
    - Output: `output/final_annotation_csv/final_annotations.csv` with 1,000 articles and columns `id`, `title`, `description`, `topic`, `sentiment`.

## Comparative Analysis
- Run `python scripts/comparative_analysis.py` after `finalize_annotations.py` to compare topic and sentiment distributions across outlets and over time.
- Joins `final_annotations.csv` to `data/final_news.csv` by `id` and compares four groupings:
    - **Outlet:** outlets with at least 30 articles; most outlets have only a few articles.
    - **Country:** `search_country` (`ca` or `us`).
    - **Political bias:** MBFC political bias groups with at least 30 articles.
    - **Month:** publication month.
- For each grouping, `topic_by_<grouping>.csv` and `sentiment_by_<grouping>.csv` give counts and shares per group with 95% CIs from 5,000 bootstrap resamples. Whole outlets are resampled for country and political bias, because articles from the same outlet are related; single articles otherwise.
- A chi-square permutation test (5,000 permutations, seed `570`) checks whether the topic or sentiment mix differs across groups:
    - Outlet: shuffled within month, so the month is held constant.
    - Month: shuffled within outlet, so the outlet is held constant.
    - Country and political bias: each outlet belongs to one group, so whole outlets are shuffled between groups.
- Results are printed and saved to `output/comparative_analysis/`, with all tests in `permutation_tests.csv`. Use `--output DIR` to choose another folder.
