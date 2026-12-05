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

## Annotation Disagreement Figures

Run `python scripts/disagreement_plot.py` after the double-annotation agreement
script. Two standalone heatmaps use the original paired labels in
`merged_annotations.csv`:

- `figure_1_topic_disagreements`: Topic annotation disagreements.
- `figure_2_sentiment_disagreements`: Sentiment annotation disagreements.

Off-diagonal cells show disagreement counts; gray diagonal cells indicate
agreement. Both heatmaps share the same count scale. Topic labels are T1–T6
from Codebook v2. Put the disagreement totals (23/150 topic, 12/150 sentiment)
and diagonal explanation in the report captions, not inside the images.

The vector PDFs and 300-dpi PNG previews are saved in `output/disagreement_plot/`.
Use `--input FILE` and `--output DIR` to change the input file and output folder.
Plotting functions live in `src/disagreement_plot.py`.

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

## Analysis Figures

Run `python scripts/analysis_plot.py` (or `python -m scripts.analysis_plot`) after
comparative analysis. Four separate main report charts are saved as 300-dpi PNG
and vector PDF files in `output/analysis_plot/`:

- `figure_2a_topic_by_outlet`: outlet-by-topic heatmap with within-outlet percentages.
- `figure_2b_sentiment_by_outlet`: horizontal sentiment composition bars.
- `figure_3a_topic_by_month`: six topic trend lines.
- `figure_3b_sentiment_by_month`: three sentiment trend lines.

All figures are designed at their final single-column width of **3.3 inches**,
using embedded Times New Roman (with serif fallbacks) and 8–8.5 pt text. Vector
PDF exports preserve this exact width; PNG files are previews. Shared styling,
category colors, and abbreviated outlet names live in `src/plot_style.py`.
Internal titles, panel letters, sample sizes, topic definitions, and explanatory
footnotes are omitted; include necessary context in the report captions.

Both outlet charts use the same eight outlets with at least 30 articles, ordered
by article count. Topic heatmap colors span 0–40%; if a future input exceeds 40%,
the scale expands to 0–100% rather than clipping values. All sentiment segments
are retained, with narrow-segment percentages placed below their bars. The
sentiment x-axis ticks are 0%, 25%, 50%, 75%, and 100%.

Monthly charts show abbreviated months without sample sizes. All six topic lines
remain visible on a 0–70% y-axis (expanding to 0–100% if needed); sentiment uses
0–100%. Topic IDs T1–T6 follow Codebook v2. No bootstrap or permutation tests are
rerun, and these descriptive charts do not establish pairwise significance.

Use `--supplementary` to save eight point-range figures with the existing 95%
bootstrap CIs in `output/analysis_plot/appendix/`: topic and sentiment by country,
political bias, outlet, and month. Country means API search country, not event
location. Country and political-bias CIs resample whole outlets; outlet and month
CIs resample articles. Political-bias groups retain the existing 30-article cutoff.

`--input DIR` and `--output DIR` change source and destination folders. Plotting
functions live in `src/analysis_plot.py`; the script only handles CLI options.
The figures reuse CSV shares and CIs without rerunning bootstrap or permutation
tests. `permutation_tests.csv` stays unchanged with all eight tests; the report
can place the four outlet/month tests in the main text and the other four in the
appendix.

## Zero-Shot Sentiment Classifier

Run a zero-shot Gemini classifier on **all 1,000 human-annotated articles**:

```sh
python3 -m pip install -r requirements.txt
# Set GEMINI_API_KEY in your environment or this project's .env file.
python3 scripts/llm_evaluation.py --dry-run
python3 scripts/llm_evaluation.py
```

The default model is `gemini-2.5-flash-lite`, following the restaurant-review
project. Use `--model MODEL` to select another compatible Gemini model.
The implementation uses Google's [OpenAI-compatible API](https://ai.google.dev/gemini-api/docs/openai)
with a structured JSON sentiment response and temperature 0. Model outputs can
still vary between runs.

The prompt follows the sentiment definitions and rules in Codebook v2, with
**no labeled examples**. Each request contains only the title and description;
human labels, topics, outlet information, and article IDs are not sent to the
model. Human labels are joined afterward for evaluation. There is no training
or train/test split. This is a **full-dataset zero-shot evaluation**.

Results go to `output/llm_evaluation/`:

- `llm_prompt.txt` and `run.json`: exact prompt, requested model, settings, and
  a copy of the input data for checking resumed runs. A changed dataset, prompt, or model requires a new
  `--output` directory to avoid mixing runs.
- `llm_raw_answers.csv`: predictions, raw JSON responses, and returned model
  versions, saved after every valid response. Rerunning resumes completed work.
- `llm_metrics.json`: accuracy, macro-F1, weighted-F1, and an always-Neutral
  baseline (79.3% accuracy on the current full dataset).
- `llm_per_class_metrics.csv`: Positive, Negative, and Neutral precision, recall,
  F1, human support, and predicted counts. Undefined ratios are reported as 0.
- `llm_confusion_matrix.csv`: counts with human labels as rows and model labels
  as columns, including all three classes even if one is never predicted.
- `llm_annotations.csv`: articles, human labels, predictions, and correctness.
- `llm_error_breakdown.csv`: accuracy and sample size by human topic and
  annotation source.
- `llm_errors_for_review.csv`: misclassified articles with blank `error_category`
  and `analysis_notes` fields for manual review. Existing review notes are
  preserved when evaluation is repeated.

### LLM Confusion Matrix Figure

Run `python scripts/llm_evaluation_plot.py` after evaluation. It reads the existing
`llm_confusion_matrix.csv` without API calls or changes to evaluation results.
The 3.3-inch vector PDF and PNG preview are saved as
`output/llm_evaluation_plot/llm_sentiment_confusion_matrix`.

Rows are human labels; columns are LLM predictions. Each cell shows a count and
its percentage within the human-label row. Colors represent row percentages on
a 0–100% scale. The display order (Negative, Neutral, Positive), serif fonts, and
compact layout match the other paper figures. A class with no human examples
shows N/A rather than an undefined percentage. Use `--input FILE` and `--output
DIR` to change paths. Plotting functions live in `src/llm_evaluation_plot.py`.

## Topic Characterization with TF-IDF

Run `python3 scripts/topic_characterization.py` to get the top 10 TF-IDF words
per topic using titles and descriptions from `output/gold_standard.csv`.
Results are saved to `output/topic_characterization/topic_tfidf.csv`.

## Topic Characterization with Claude Opus 5.5

We used Claude Opus 5.5 under medium effort with this [prompt](output/llm_topic_characterization/prompt.txt),
`gold_standard.csv`, and `codebook_v2.md` to produce representative summaries for
each topic. The prompt and summaries are kept in
`output/llm_topic_characterization/`.
