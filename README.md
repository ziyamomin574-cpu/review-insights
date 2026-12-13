# Review Insights

Review Insights is a Streamlit dashboard for exploring product reviews and their extracted issue types, recommendation signals, and customer-service mentions.

## Features

- Summary metrics for total reviews, recommendations, non-recommendations, and customer-service mentions
- Charts showing issue types and recommendation sentiment
- Review Explorer with issue-type filtering and keyword search
- Light and dark themes
- A rule-based extraction script that labels reviews using keyword matching

## Requirements

- Python 3.9 or later
- Streamlit
- pandas
- Plotly

Install the Python packages with:

```bash
python -m pip install streamlit pandas plotly
```

## Run the dashboard

From the project directory, run:

```bash
streamlit run app.py
```

The dashboard reads `reviews_extracted.csv`. The current `DATA_PATH` in `app.py` points to the original local Windows path, so update it to the location of `reviews_extracted.csv` when running this project from another computer or folder.

## Extract review insights

`extract_review_insights.py` reads `reviews_to_extract.csv`, adds the `issue_type`, `would_recommend`, and `mentions_customer_service` columns, and writes the result to `reviews_extracted.csv`.

The input CSV must include a `review_text` column. Before running the script, update `SOURCE_DIR` near the top of `extract_review_insights.py` to the folder containing `reviews_to_extract.csv`. The script also writes a copy of the output beside itself.

Run the extractor with:

```bash
python extract_review_insights.py
```

The extractor uses keyword-based rules; its labels are heuristic and may need manual review.

## Project files

- `app.py` — Streamlit dashboard
- `extract_review_insights.py` — review labeling and CSV export script
- `reviews_extracted.csv` — review data used by the dashboard
