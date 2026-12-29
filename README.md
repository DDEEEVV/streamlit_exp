# Regional time series explorer

[Analysis](study.py) · [Tests](test_study.py) · [Original work](app.py)

Filter a historical monthly dataset, compare regions and export the selected series from Streamlit.

## What the results show

The app now loads 31 months of regional aggregates using a repository-relative path. Compare the same date range across regions and export the subset. No personal information is requested.

## Explore the results

Open `docs/index.html` in a browser after cloning. Choose a metric, filter rows by label and export the displayed data as CSV. The report works offline.

To rebuild the report and run its tests from this directory, use Python 3.10+ with the standard library.

```sh
python3 study.py
python3 -m unittest -v test_study
```

### Optional Streamlit app

Use a virtual environment for the interactive controls. These dependencies cover the displayed entry point.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Method and limits

Group reported new cases by WHO region and month. Retain signed corrections and exclude unlabeled regions. Date coverage may be partial. Counts reflect historical reporting and are unsuitable for current health decisions.

**Data source** — Aggregated classroom snapshot from [Project 2](https://github.com/DDEEEVV/Project_2), WHO-COVID-19-global-data.csv.

## Project history

This analysis extends the original coursework. The tests cover the new analysis and its documented fixtures. Legacy notebooks and integrations may require their original environment.
