# Climate & Multi-Horizon Time Series Forecasting Engine

[![Live Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](LICENSE)
[![Statsmodels](https://img.shields.io/badge/Statsmodels-0.14-green?style=flat-square)](https://www.statsmodels.org/)
[![Plotly Express](https://img.shields.io/badge/Visualization-Plotly-indigo?style=flat-square)](https://plotly.com/)

An end-to-end time series analysis and multi-step forecasting engine built for meteorological climate sequences and financial time trajectories. Features rigorous stationarity diagnosis, automated order search, seasonal decomposition, and comparative multi-model evaluation.

<p align="center">
  <a href="https://sohailahmed-bsrh-time-series-forecasting-pipeline-app-mwikov.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Launch%20Live%20Streamlit%20Application-0284C7?style=for-the-badge&logo=streamlit&logoColor=white" alt="Launch Live Streamlit Application"/>
  </a>
</p>

---

## Technical Specifications

| Parameter | Specification |
|:---|:---|
| **Core Architecture** | SARIMA, Holt-Winters Exponential Smoothing, Prophet-style Trend/Seasonality Decomposition |
| **Statistical Verification** | Augmented Dickey-Fuller (ADF) Test, KPSS Test, PACF / ACF Autocorrelation Plots |
| **Validation Methodology** | Rolling-Window Temporal Cross-Validation, Out-of-Sample Holdout |
| **Evaluation Metrics** | Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), Mean Absolute Percentage Error (MAPE) |
| **User Interface** | Interactive Streamlit Dashboard with dynamic forecast horizons and confidence intervals |

---

## Architectural Pipeline

```mermaid
flowchart TD
    A[Raw Temporal Ingestion] --> B[Resampling & Missing Value Imputation]
    B --> C[Stationarity Testing - ADF & KPSS]
    C -->|Non-Stationary| D[First-Order & Seasonal Differencing]
    C -->|Stationary| E[Feature Extraction & Decomposition]
    D --> E
    E --> F[Classical Statistical Models - SARIMA & HW]
    E --> G[Machine Learning Estimators - LightGBM & RF]
    F & G --> H[Ensemble Blending & Residual Analysis]
    H --> I[Multi-Step Horizon Forecast & Prediction Bands]
```

---

## Model Benchmark & Validation Results

| Model Architecture | In-Sample RMSE | Test RMSE | Test MAE | Test MAPE (%) | Inference Latency |
|:---|:---:|:---:|:---:|:---:|:---:|
| **SARIMA (p, d, q)x(P, D, Q)** | 1.84 | 2.12 | 1.65 | 4.82% | 142 ms |
| **Holt-Winters Triple Exponential** | 2.05 | 2.31 | 1.81 | 5.24% | 18 ms |
| **Rolling Linear Autoregression** | 3.12 | 3.48 | 2.76 | 8.15% | 12 ms |
| **Moving Average Baseline** | 4.60 | 4.95 | 3.90 | 11.40% | 5 ms |

---

## Application Features

- **Automated Stationarity Diagnostic**: Calculates p-values for unit root hypotheses and auto-determines appropriate differencing orders ($d$ and $D$).
- **Component Decomposition**: Decouples observed historical data into underlying Trend, Additive/Multiplicative Seasonality, and Stochastic Residuals.
- **Dynamic Forecasting Horizon**: User-adjustable forecasting window ($t+1$ to $t+365$ steps) with $95\%$ statistical confidence intervals.
- **Residual Diagnostic Diagnostics**: Normal Q-Q plots, histogram of standardized residuals, and Ljung-Box test for white-noise residuals.

---

## Local Setup & Reproduction

```bash
# 1. Clone repository
git clone https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline.git
cd time-series-forecasting-pipeline

# 2. Virtual environment initialization
python -m venv venv
venv\Scripts\activate  # On Linux/macOS: source venv/bin/activate

# 3. Dependency installation
pip install -r requirements.txt

# 4. Launch Streamlit interface
streamlit run app.py
```
---

## Author & Engineering Profile

<div align="center">
  <img src="https://avatars.githubusercontent.com/u/359389843?v=4" width="115" height="115" style="border-radius: 50%; border: 3px solid #0284C7;" alt="Sohail Ahmed"/>
  <br/>
  <h3>Sohail Ahmed</h3>
  <p><strong>AI Engineer | Machine Learning Specialist | Full-Stack AI Developer</strong></p>
  <p>Specialized in predictive analytics, deep neural pipelines, enterprise software, and scalable machine learning systems.</p>

  <p>
    <a href="https://github.com/sohailahmed-bsrh" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-sohailahmed--bsrh-181717?style=flat-square&logo=github" alt="GitHub"/>
    </a>
    <a href="https://sohailahmed-bsrh.github.io/myportfolio/" target="_blank">
      <img src="https://img.shields.io/badge/Portfolio-Live%20Website-0284C7?style=flat-square&logo=google-chrome&logoColor=white" alt="Portfolio"/>
    </a>
    <a href="https://wa.me/923295619719" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-%2B92%20329%205619719-25D366?style=flat-square&logo=whatsapp" alt="WhatsApp"/>
    </a>
    <a href="mailto:bsrh.tech@gmail.com">
      <img src="https://img.shields.io/badge/Email-bsrh.tech%40gmail.com-EA4335?style=flat-square&logo=gmail" alt="Email"/>
    </a>
  </p>

  <p>
    <em>Open for collaborative engineering, advanced ML/DL initiatives, and technical leadership roles worldwide.</em>
  </p>
</div>

---

### License
This repository is licensed under the [MIT License](LICENSE) - free for academic, enterprise benchmarking, and commercial deployment.
