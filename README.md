# Atmospheric Time Series Forecasting & Trend Pipeline

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Status: Production](https://img.shields.io/badge/Status-Production%20Live-brightgreen.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)

## Executive Overview
A temporal analytics and forecasting pipeline designed to model atmospheric observations, assess stationarity, and generate forward projections.

🔗 **Live Public Application:** [https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)

---

## Key Features & Analytics Capabilities
- **Historical**: Historical Trend & Moving Averages tracking multi-period rolling statistics.
- **Forward**: Forward Forecast Engine generating configurable prediction horizons with confidence bounds.
- **Walk-Forward**: Walk-Forward Evaluation calculating RMSE, MAE, and MAPE error metrics.
- **Decomposition**: Decomposition breakdown isolating trend, seasonality, and residual components.
- **Technical**: Technical documentation on stationarity transformations and forecasting assumptions.

---

## Dataset & Model Specifications

- **Dataset Description:** Daily Climate Time Series dataset (114 sequential time points, measuring mean temperature, humidity, wind speed, and atmospheric pressure).
- **Model Architecture & Methodology:** Auto-regressive and exponential smoothing time-series pipeline with Augmented Dickey-Fuller (ADF) testing and seasonal decomposition.
- **Interface & Framework:** Built with Python, Streamlit, Plotly Express, and Scikit-Learn / Ultralytics.

---

## Local Setup & Installation

To run this application locally on your workstation:

```bash
# 1. Clone repository
git clone https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline.git
cd time-series-forecasting-pipeline

# 2. Create and activate virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Streamlit application
streamlit run app.py
```

The application will launch in your browser at `http://localhost:8501`.

---

## Cloud Deployment

This repository is optimized for deployment on **Streamlit Community Cloud**:
- **Main file path:** `app.py`
- **Branch:** `main`
- **Python version:** 3.10+
- **Live Deployment URL:** [https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)

---

## Author & Engineering Attribution

**Sohail Ahmed**  
AI & Data Science Engineer  
- **GitHub:** [@sohailahmed-bsrh](https://github.com/sohailahmed-bsrh)  
- **Portfolio:** [sohailahmed.devsil.com](https://sohailahmed.devsil.com)  
- **LinkedIn:** [sohail-ahmed-bsrh](https://linkedin.com/in/sohail-ahmed-bsrh)
