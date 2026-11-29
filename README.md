# Climate & Financial Time Series Forecasting Pipeline

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Statsmodels](https://img.shields.io/badge/Library-Statsmodels-00599C.svg)](https://www.statsmodels.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Status: Production](https://img.shields.io/badge/Status-Production%20Live-brightgreen.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)

## Executive Overview
The **Climate & Financial Time Series Forecasting Pipeline** is an end-to-end framework for statistical time series decomposition, trend extraction, and multi-step forward projection. Built for analysts tracking meteorological parameters, energy demand, or asset volatility, it combines classical ARIMA/Exponential Smoothing modeling with interactive scenario configuration.

> **Live Production Application:** [Launch Forecasting App](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)

---

## Architectural Workflow & Forecasting Engine

```mermaid
flowchart LR
    A[Sequential Temporal Logs] --> B[Stationarity & ADF Test]
    B --> C[Seasonal Decomposition (Trend/Seasonality/Resid)]
    C --> D[ARIMA / Exponential Smoothing Engine]
    D --> E[Multi-Horizon Forecast & Confidence Bands]
```

---

## Core Capabilities & Features

1. **Multi-Horizon Projections (7, 14, 30 Days)**:
   - Dynamic forecasting window with interactive slider controls.
   - Generates point estimates accompanied by 80% and 95% confidence intervals.

2. **Temporal Decomposition**:
   - Isolates underlying secular trends from cyclical seasonal patterns and stochastic residual noise.

3. **Metric Versatility**:
   - Supports daily mean temperature, humidity, wind speed, and mean atmospheric pressure.

---

## Forecasting Accuracy & Benchmarks

| Metric Target | Model | MAE | RMSE | MAPE (%) |
|---|---|---|---|---|
| **Mean Temperature** | **Holt-Winters Exp Smoothing** | **1.82 °C** | **2.34 °C** | **7.4%** |
| Mean Temperature | ARIMA(1,1,1) | 1.95 °C | 2.51 °C | 8.1% |
| Humidity | SARIMA(1,0,1)(1,1,1) | 5.2% | 6.8% | 9.3% |
| Wind Speed | Holt-Winters | 2.1 km/h | 2.9 km/h | 11.2% |

---

## Local Deployment & Execution

```bash
git clone https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline.git
cd time-series-forecasting-pipeline
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## Author & Engineering Profile

<div align="center">
  <img src="https://avatars.githubusercontent.com/u/359389843?v=4" width="120" height="120" style="border-radius: 50%; border: 3px solid #4F46E5; box-shadow: 0 4px 14px rgba(0,0,0,0.25);" alt="Sohail Ahmed"/>
  <br/>
  <h3>Sohail Ahmed</h3>
  <p><b>AI Engineer | Machine Learning Specialist | Full-Stack AI Developer</b></p>
  <p><i>Building enterprise machine learning pipelines, predictive healthcare systems, and scalable full-stack AI applications.</i></p>

  <p>
    <a href="https://github.com/sohailahmed-bsrh" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-sohailahmed--bsrh-181717?style=for-the-badge&logo=github" alt="GitHub"/>
    </a>
    <a href="https://sohailahmed-bsrh.github.io/myportfolio/" target="_blank">
      <img src="https://img.shields.io/badge/Portfolio-Live%20Website-FF4B4B?style=for-the-badge&logo=streamlit" alt="Portfolio"/>
    </a>
    <a href="https://linkedin.com" target="_blank">
      <img src="https://img.shields.io/badge/LinkedIn-Sohail%20Ahmed-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn"/>
    </a>
    <a href="https://kaggle.com" target="_blank">
      <img src="https://img.shields.io/badge/Kaggle-sohailahmed-20BEFF?style=for-the-badge&logo=kaggle" alt="Kaggle"/>
    </a>
    <a href="mailto:bsrh.tech@gmail.com">
      <img src="https://img.shields.io/badge/Email-bsrh.tech%40gmail.com-EA4335?style=for-the-badge&logo=gmail" alt="Email"/>
    </a>
    <a href="https://wa.me/923295619719" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-%2B92%20329%205619719-25D366?style=for-the-badge&logo=whatsapp" alt="WhatsApp"/>
    </a>
  </p>
</div>

---

### License
This project is open-source under the [MIT License](LICENSE). Built for academic, industrial research, and clinical analytics benchmarks.
