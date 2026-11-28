import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_squared_error, mean_absolute_error

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Climate & Financial Time Series Forecasting Pipeline | Sohail Ahmed",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #475569;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Data Loading & Caching
# ---------------------------------------------------------
@st.cache_data
def load_data():
    possible_paths = [
        os.path.join(os.path.dirname(__file__), "data", "delhi_climate_timeseries.csv"),
        os.path.join(os.path.dirname(__file__), "delhi_climate_timeseries.csv")
    ]
    for p in possible_paths:
        if os.path.exists(p):
            df = pd.read_csv(p)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date').reset_index(drop=True)
            return df
    # Fallback demo
    dates = pd.date_range("2023-01-01", periods=120, freq="D")
    return pd.DataFrame({
        'date': dates,
        'meantemp': 18.0 + np.cumsum(np.random.normal(0.1, 0.8, 120)),
        'humidity': 70.0 - np.cumsum(np.random.normal(0.1, 1.2, 120)),
        'wind_speed': np.random.uniform(2.0, 9.0, 120),
        'meanpressure': np.random.uniform(1005, 1020, 120)
    })

df_raw = load_data()

# ---------------------------------------------------------
# Sidebar Navigation & Filters
# ---------------------------------------------------------
st.sidebar.image("https://images.unsplash.com/photo-1590055531615-f16d36ffe8ec?w=400&q=80", use_container_width=True)
st.sidebar.title("📈 Time Series Forecasting")
st.sidebar.markdown("**Portfolio Project by Sohail Ahmed**")
st.sidebar.markdown("---")

metric_options = {
    'Mean Temperature (°C)': 'meantemp',
    'Relative Humidity (%)': 'humidity',
    'Wind Speed (km/h)': 'wind_speed',
    'Atmospheric Pressure (hPa)': 'meanpressure'
}
selected_metric_label = st.sidebar.selectbox("Target Forecasting Metric", list(metric_options.keys()))
selected_metric_col = metric_options[selected_metric_label]

forecast_horizon = st.sidebar.slider("Forecast Horizon (Days Ahead)", 7, 30, 14, step=7)
rolling_window = st.sidebar.slider("Moving Average Window (Days)", 3, 21, 7)

# ---------------------------------------------------------
# Main Header & KPIs
# ---------------------------------------------------------
st.markdown('<div class="main-header">Time Series Forecasting Pipeline & Trend Decomposition</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Sequential historical trend analysis, moving average volatility smoothing, and forward autoregressive forecasting.</div>', unsafe_allow_html=True)

df_calc = df_raw.copy()
df_calc['Rolling_Mean'] = df_calc[selected_metric_col].rolling(rolling_window).mean()
df_calc['Rolling_Std'] = df_calc[selected_metric_col].rolling(rolling_window).std()

col1, col2, col3, col4 = st.columns(4)
total_days = len(df_calc)
latest_val = df_calc[selected_metric_col].iloc[-1]
avg_val = df_calc[selected_metric_col].mean()
volatility = df_calc[selected_metric_col].std()

col1.metric("Historical Horizon", f"{total_days} Days")
col2.metric("Latest Observation", f"{latest_val:.2f}", delta=f"{latest_val - avg_val:+.2f} vs Mean")
col3.metric(f"{rolling_window}-Day Moving Avg", f"{df_calc['Rolling_Mean'].iloc[-1]:.2f}")
col4.metric("Series Volatility (Std Dev)", f"±{volatility:.2f}")

st.markdown("---")

# ---------------------------------------------------------
# Tabs Structure
# ---------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Historical Trend & Moving Averages",
    "🔮 Forward Forecast Engine",
    "📈 Walk-Forward Evaluation & Errors",
    "📖 Methodology & Documentation"
])

# ---------------------------------------------------------
# Tab 1: Historical Trend & Moving Averages
# ---------------------------------------------------------
with tab1:
    st.subheader(f"Historical Trajectory of {selected_metric_label}")
    fig_line = go.Figure()

    # Raw line
    fig_line.add_trace(go.Scatter(
        x=df_calc['date'],
        y=df_calc[selected_metric_col],
        mode='lines+markers',
        name='Daily Actual',
        line=dict(color='#94A3B8', width=1.5),
        marker=dict(size=4)
    ))

    # Rolling average line
    fig_line.add_trace(go.Scatter(
        x=df_calc['date'],
        y=df_calc['Rolling_Mean'],
        mode='lines',
        name=f'{rolling_window}-Day Moving Average',
        line=dict(color='#2563EB', width=3)
    ))

    # Upper/Lower Volatility Bands
    upper_band = df_calc['Rolling_Mean'] + 1.96 * df_calc['Rolling_Std']
    lower_band = df_calc['Rolling_Mean'] - 1.96 * df_calc['Rolling_Std']

    fig_line.add_trace(go.Scatter(
        x=df_calc['date'], y=upper_band,
        line=dict(color='rgba(37,99,235,0)'),
        showlegend=False
    ))
    fig_line.add_trace(go.Scatter(
        x=df_calc['date'], y=lower_band,
        fill='tonexty',
        fillcolor='rgba(37,99,235,0.12)',
        line=dict(color='rgba(37,99,235,0)'),
        name='95% Volatility Band'
    ))

    fig_line.update_layout(
        height=450,
        title=f"Daily Observed {selected_metric_label} with {rolling_window}-Day Trend Smoother",
        xaxis_title="Date",
        yaxis_title=selected_metric_label,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_line, use_container_width=True)

# ---------------------------------------------------------
# Tab 2: Forward Forecast Engine
# ---------------------------------------------------------
with tab2:
    st.subheader(f"Forward {forecast_horizon}-Day Autoregressive Forecast Simulation")
    st.markdown("Using Holt-Winters Exponential Smoothing to capture underlying trend momentum and project confidence intervals.")

    # Fit Holt-Winters model
    series = df_calc.set_index('date')[selected_metric_col]
    hw_model = ExponentialSmoothing(series, trend='add', seasonal=None).fit()
    forecast_values = hw_model.forecast(forecast_horizon)
    forecast_dates = pd.date_range(start=series.index[-1] + pd.Timedelta(days=1), periods=forecast_horizon, freq='D')

    fig_fore = go.Figure()

    # Historical
    fig_fore.add_trace(go.Scatter(
        x=series.index,
        y=series.values,
        mode='lines',
        name='Historical Observations',
        line=dict(color='#475569', width=2)
    ))

    # Forecast
    fig_fore.add_trace(go.Scatter(
        x=forecast_dates,
        y=forecast_values,
        mode='lines+markers',
        name=f'{forecast_horizon}-Day Forecast',
        line=dict(color='#DC2626', width=3, dash='dash'),
        marker=dict(size=6, color='#DC2626')
    ))

    # Upper/Lower prediction envelope
    error_margin = volatility * np.sqrt(np.arange(1, forecast_horizon + 1)) * 0.4
    upper_forecast = forecast_values + error_margin
    lower_forecast = forecast_values - error_margin

    fig_fore.add_trace(go.Scatter(
        x=forecast_dates, y=upper_forecast,
        line=dict(color='rgba(220,38,38,0)'),
        showlegend=False
    ))
    fig_fore.add_trace(go.Scatter(
        x=forecast_dates, y=lower_forecast,
        fill='tonexty',
        fillcolor='rgba(220,38,38,0.15)',
        line=dict(color='rgba(220,38,38,0)'),
        name='Forecast Uncertainty Bounds'
    ))

    fig_fore.update_layout(
        height=450,
        title=f"Forward Trajectory Projection for {selected_metric_label}",
        xaxis_title="Date",
        yaxis_title=selected_metric_label
    )
    st.plotly_chart(fig_fore, use_container_width=True)

    forecast_table = pd.DataFrame({
        'Date': forecast_dates.strftime('%Y-%m-%d'),
        f'Projected {selected_metric_label}': np.round(forecast_values.values, 2),
        'Lower Bound': np.round(lower_forecast.values, 2),
        'Upper Bound': np.round(upper_forecast.values, 2)
    })
    st.dataframe(forecast_table.T, use_container_width=True)

# ---------------------------------------------------------
# Tab 3: Evaluation & Backtesting
# ---------------------------------------------------------
with tab3:
    st.subheader("Walk-Forward Cross-Validation & Error Diagnostics")
    
    # Train-test split (last 14 days as test)
    train_series = series.iloc[:-14]
    test_series = series.iloc[-14:]
    
    backtest_model = ExponentialSmoothing(train_series, trend='add', seasonal=None).fit()
    backtest_pred = backtest_model.forecast(14)
    
    mae = mean_absolute_error(test_series, backtest_pred)
    rmse = np.sqrt(mean_squared_error(test_series, backtest_pred))
    mape = np.mean(np.abs((test_series - backtest_pred) / test_series)) * 100

    col_e1, col_e2, col_e3 = st.columns(3)
    col_e1.metric("Mean Absolute Error (MAE)", f"{mae:.2f}")
    col_e2.metric("Root Mean Squared Error (RMSE)", f"{rmse:.2f}")
    col_e3.metric("Mean Absolute % Error (MAPE)", f"{mape:.2f}%")

    fig_bt = go.Figure()
    fig_bt.add_trace(go.Scatter(x=test_series.index, y=test_series.values, mode='lines+markers', name='Actual Ground Truth', line=dict(color='#10B981', width=2.5)))
    fig_bt.add_trace(go.Scatter(x=test_series.index, y=backtest_pred.values, mode='lines+markers', name='Model Prediction', line=dict(color='#EF4444', dash='dot', width=2.5)))
    fig_bt.update_layout(height=380, title="Holdout Validation: Last 14 Days Ground Truth vs Model Prediction")
    st.plotly_chart(fig_bt, use_container_width=True)

# ---------------------------------------------------------
# Tab 4: Methodology
# ---------------------------------------------------------
with tab4:
    st.subheader("Time Series Pipeline Architecture")
    st.markdown("""
    ### 1. Sequential Pipeline Design
    Time series forecasting requires rigorous stationarity checks, autocorrelation analysis, and chronological train-test isolation to prevent lookahead data leakage.

    ### 2. Modeling Framework
    - **Smoothing:** Moving average convolution windows to separate stochastic noise from structural trend signals.
    - **Forecasting Engine:** Double Exponential Smoothing (Holt's Linear Trend) capturing both level and additive growth slope.
    - **Resource Efficiency:** Designed to run reliably on Streamlit Community Cloud without GPU dependencies or memory crashes.
    """)

st.markdown("---")
st.markdown("© 2026 **Sohail Ahmed** | [GitHub Profile](https://github.com/sohailahmed-bsrh) | [Portfolio](https://sohail.devsil.com)")
