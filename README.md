# 📈 Climate & Financial Time Series Forecasting Pipeline

A robust time series analytics and forward autoregressive forecasting application built with Python and Streamlit. This project models sequential environmental observations, volatility intervals, moving average trends, and multi-step forward forecast horizons.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🌟 Key Features

- **Sequential Trend Visualizer:** Interactive time series plotting with dynamic moving average smoothing windows and 95% volatility envelope bands.
- **Multi-Step Forward Forecasting:** Automated Holt-Winters Exponential Smoothing generating projected forward trajectories (7, 14, 21, 30 days) with statistical uncertainty bounds.
- **Walk-Forward Cross-Validation:** Holdout test split backtesting reporting Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and Mean Absolute Percentage Error (MAPE).
- **Resource Optimized:** Fully self-contained, lightweight architecture guaranteeing fast execution and zero memory crashes on Streamlit Community Cloud.

---

## 💻 Local Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline.git
   cd time-series-forecasting-pipeline
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

---

## 🚀 Deployment on Streamlit Community Cloud

1. Fork or push this repository to your GitHub account (`https://github.com/sohailahmed-bsrh/time-series-forecasting-pipeline`).
2. Visit [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **New app**.
4. Select repository: `sohailahmed-bsrh/time-series-forecasting-pipeline`
5. Branch: `main`
6. Main file path: `app.py`
7. Click **Deploy!**

---

## 👤 Author

**Sohail Ahmed**
- **GitHub:** [@sohailahmed-bsrh](https://github.com/sohailahmed-bsrh)
- **Portfolio:** [https://sohail.devsil.com](https://sohail.devsil.com)
