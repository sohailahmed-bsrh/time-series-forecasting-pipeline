<div align="center">

<img src="https://github.com/sohailahmed-bsrh.png" width="112" alt="Sohail Ahmed GitHub avatar" />

# Climate Time Series Forecasting Dashboard

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,100:2563eb&height=150&section=header&text=Climate%20Forecasting&fontSize=38&fontColor=ffffff&animation=fadeIn" alt="Animated climate forecasting banner" />

[![Streamlit deployment](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

[Source repository](https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline) · [Portfolio](https://sohail.devsil.com) · [GitHub profile](https://github.com/sohailahmed-bsrh)

</div>

## Overview

This dashboard explores a bundled daily Delhi climate series. Choose one climate measure, set a 7 to 30 day forecast horizon, inspect the historical trend and forecast, and review a holdout backtest with MAE and RMSE.

The forecast uses Holt's linear additive trend method through Statsmodels when available. A lightweight smoothing fallback is included. The chart's forecast bands are volatility-based visual ranges, not calibrated statistical confidence intervals.

## Dashboard workflow

1. Load and parse the CSV date column.
2. Select temperature, humidity, wind speed, or mean pressure.
3. Set the forecast horizon and moving-average window.
4. Compare the forward projection with a holdout backtest and inspect the error metrics.
5. Download the forecast table as CSV.

## Project structure

```text
.
├── streamlit_app/
│   ├── app.py                         # Dashboard and forecasting workflow
│   └── data/
│       └── delhi_climate_timeseries.csv
├── notebooks/`r`n│   └── time_series_forcasting.ipynb   # Companion analysis notebook
├── .streamlit/config.toml             # Streamlit theme configuration
├── app.py                             # Compatibility entry point for hosted deployment
├── requirements.txt
├── .gitignore
└── README.md
```

The app and its input CSV are grouped under `streamlit_app/`. The root `app.py` forwards older Streamlit deployment settings to the canonical app file.

## Run locally

Use Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run streamlit_app/app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

## Data and interpretation

The dashboard reads `streamlit_app/data/delhi_climate_timeseries.csv`. Its projections are an educational analysis of the supplied time series, not a meteorological warning or a decision-grade forecast. The displayed backtest reflects the current data and split used by the app.

## Author

<div align="center">
  <strong>Sohail Ahmed · AI Engineer and Data Scientist</strong><br />
  <a href="https://sohail.devsil.com">Portfolio</a> ·
  <a href="https://github.com/sohailahmed-bsrh">GitHub</a> ·
  <a href="https://www.linkedin.com/in/sohail-ahmed-devsil/">LinkedIn</a>
</div>