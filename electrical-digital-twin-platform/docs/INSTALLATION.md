# Installation Guide

## Prerequisites

- Python 3.10 or newer
- pip

## Local Setup

```bash
cd /Users/abdullah/Developer/electrical-digital-twin-platform
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the URL Streamlit prints in the terminal, usually:

```text
http://localhost:8501
```

## Optional Source Data

Place the telemetry archive in:

```text
data/raw/individual_household_electric_power_consumption.zip
```

Then restart Streamlit. The loader automatically detects and maps the source columns into the industrial asset model.

## Troubleshooting

- If Streamlit is not found, make sure the virtual environment is active and rerun `pip install -r requirements.txt`.
- If PDF export fails, reinstall `reportlab`.
- If model training feels slow with the full archive, the loader automatically resamples large datasets to keep the dashboard responsive.

