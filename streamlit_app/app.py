import os

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from sklearn.metrics import mean_absolute_error, mean_squared_error

try:
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    HAS_STATSMODELS = True
except ImportError:
    HAS_STATSMODELS = False


def fit_holt_forecast(values: np.ndarray, horizon: int) -> np.ndarray:
    if HAS_STATSMODELS:
        return ExponentialSmoothing(values, trend="add", seasonal=None).fit().forecast(horizon)
    alpha, beta = 0.35, 0.15
    level = float(values[0])
    trend = float(values[1] - values[0]) if len(values) > 1 else 0.0
    for val in values[1:]:
        prev_level = level
        level = alpha * float(val) + (1 - alpha) * (level + trend)
        trend = beta * (level - prev_level) + (1 - beta) * trend
    return np.array([level + (i + 1) * trend for i in range(horizon)])

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Time Series Forecasting Pipeline | Sohail Ahmed",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Custom CSS & Typography
# ---------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

[data-testid="stAppViewContainer"] {
    background-color: #F8FAFC;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1320px;
}

.hero-banner {
    background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #2563EB 100%);
    padding: 2rem 2.25rem;
    border-radius: 16px;
    color: #FFFFFF;
    margin-bottom: 1.5rem;
    box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.18);
}

.hero-badge {
    display: inline-block;
    background: rgba(56, 189, 248, 0.16);
    color: #7DD3FC;
    border: 1px solid rgba(125, 211, 252, 0.35);
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
}

.hero-title {
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0 0 0.4rem 0;
    color: #FFFFFF;
    line-height: 1.2;
}

.hero-subtitle {
    font-size: 0.98rem;
    color: #CBD5E1;
    margin: 0;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 1.1rem 1.25rem;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
}

.kpi-label {
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 0.35rem;
}

.kpi-value {
    font-size: 1.6rem;
    font-weight: 700;
    color: #0F172A;
    line-height: 1.15;
}

.kpi-sub {
    font-size: 0.78rem;
    color: #64748B;
    margin-top: 0.25rem;
}

.sidebar-card {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 0.85rem 1rem;
    margin-bottom: 0.75rem;
    font-size: 0.86rem;
    color: #334155;
}

.app-footer {
    text-align: center;
    color: #64748B;
    font-size: 0.85rem;
    padding: 1.5rem 0 0.5rem 0;
    border-top: 1px solid #E2E8F0;
    margin-top: 2.5rem;
}
</style>
""",
    unsafe_allow_html=True,
)


def render_kpi(label: str, value: str, sub: str = "") -> None:
    sub_html = f"<div class='kpi-sub'>{sub}</div>" if sub else ""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig: go.Figure, height: int = 400) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(family="Inter, sans-serif", color="#0F172A", size=12),
        title_font=dict(size=15, color="#0F172A"),
        margin=dict(l=20, r=20, t=50, b=30),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        hovermode="x unified",
    )
    return fig


# ---------------------------------------------------------
# Data Loading & Caching
# ---------------------------------------------------------
@st.cache_data
def load_data() -> pd.DataFrame:
    possible_paths = [
        os.path.join(os.path.dirname(__file__), "data", "delhi_climate_timeseries.csv"),
        os.path.join(os.path.dirname(__file__), "delhi_climate_timeseries.csv"),
    ]
    for path in possible_paths:
        if os.path.exists(path):
            df = pd.read_csv(path)
            df["date"] = pd.to_datetime(df["date"], errors="coerce")
            df = df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
            return df

    rng = np.random.default_rng(42)
    dates = pd.date_range("2023-01-01", periods=120, freq="D")
    return pd.DataFrame(
        {
            "date": dates,
            "meantemp": 18.0 + np.cumsum(rng.normal(0.1, 0.8, 120)),
            "humidity": 70.0 - np.cumsum(rng.normal(0.1, 1.2, 120)),
            "wind_speed": rng.uniform(2.0, 9.0, 120),
            "meanpressure": rng.uniform(1005, 1020, 120),
        }
    )


df_raw = load_data()

# ---------------------------------------------------------
# Sidebar Navigation & Controls
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("### Time Series Controls")
    st.markdown(
        """
        <div class="sidebar-card">
            <strong>Portfolio Project</strong><br>
            Engineered by <strong>Sohail Ahmed</strong><br>
            <a href="https://sohail.devsil.com" target="_blank" style="color:#2563EB;text-decoration:none;">sohail.devsil.com</a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    metric_options = {
        "Mean Temperature (°C)": "meantemp",
        "Relative Humidity (%)": "humidity",
        "Wind Speed (km/h)": "wind_speed",
        "Atmospheric Pressure (hPa)": "meanpressure",
    }
    selected_metric_label = st.selectbox(
        "Target Forecasting Metric", list(metric_options.keys())
    )
    selected_metric_col = metric_options[selected_metric_label]

    forecast_horizon = st.slider("Forecast Horizon (Days Ahead)", 7, 30, 14, step=7)
    rolling_window = st.slider("Moving Average Window (Days)", 3, 21, 7)

# ---------------------------------------------------------
# Hero Header & KPIs
# ---------------------------------------------------------
st.markdown(
    """
<div class="hero-banner">
    <div class="hero-badge">Time Series &bull; Holt-Winters Forecasting</div>
    <h1 class="hero-title">Climate Time Series Forecasting &amp; Trend Pipeline</h1>
    <p class="hero-subtitle">
        Historical trend smoothing, volatility bands, Holt-Winters exponential smoothing forecasts, and walk-forward backtesting.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

df_calc = df_raw.copy()
df_calc[selected_metric_col] = pd.to_numeric(
    df_calc[selected_metric_col], errors="coerce"
).interpolate()
df_calc["Rolling_Mean"] = df_calc[selected_metric_col].rolling(rolling_window).mean()
df_calc["Rolling_Std"] = df_calc[selected_metric_col].rolling(rolling_window).std()

total_days = len(df_calc)
latest_val = float(df_calc[selected_metric_col].iloc[-1])
avg_val = float(df_calc[selected_metric_col].mean())
volatility = float(df_calc[selected_metric_col].std())
latest_ma = float(df_calc["Rolling_Mean"].iloc[-1])

k1, k2, k3, k4 = st.columns(4)
with k1:
    render_kpi("Historical Horizon", f"{total_days:,} Days", "Sequential observations")
with k2:
    render_kpi("Latest Observation", f"{latest_val:.2f}", f"{latest_val - avg_val:+.2f} vs period mean")
with k3:
    render_kpi(f"{rolling_window}-Day Moving Avg", f"{latest_ma:.2f}", "Smoothed trend level")
with k4:
    render_kpi("Series Volatility", f"±{volatility:.2f}", "Standard deviation")

st.write("")

# ---------------------------------------------------------
# Tabs Structure
# ---------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Historical Trend",
        "Forward Forecast",
        "Walk-Forward Backtest",
        "Data & Methodology",
    ]
)

series_values = df_calc[selected_metric_col].to_numpy(dtype=float)
series_dates = df_calc["date"]

with tab1:
    fig_line = go.Figure()
    fig_line.add_trace(
        go.Scatter(
            x=series_dates,
            y=df_calc[selected_metric_col],
            mode="lines+markers",
            name="Daily Actual",
            line=dict(color="#94A3B8", width=1.5),
            marker=dict(size=4),
        )
    )
    fig_line.add_trace(
        go.Scatter(
            x=series_dates,
            y=df_calc["Rolling_Mean"],
            mode="lines",
            name=f"{rolling_window}-Day Moving Avg",
            line=dict(color="#2563EB", width=3),
        )
    )
    upper_band = df_calc["Rolling_Mean"] + 1.96 * df_calc["Rolling_Std"]
    lower_band = df_calc["Rolling_Mean"] - 1.96 * df_calc["Rolling_Std"]
    fig_line.add_trace(
        go.Scatter(
            x=series_dates,
            y=upper_band,
            line=dict(color="rgba(37,99,235,0)"),
            showlegend=False,
        )
    )
    fig_line.add_trace(
        go.Scatter(
            x=series_dates,
            y=lower_band,
            fill="tonexty",
            fillcolor="rgba(37,99,235,0.12)",
            line=dict(color="rgba(37,99,235,0)"),
            name="95% Volatility Band",
        )
    )
    fig_line.update_layout(
        title=f"Daily {selected_metric_label} with {rolling_window}-Day Trend Smoother",
        xaxis_title="Date",
        yaxis_title=selected_metric_label,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(style_fig(fig_line, 440), use_container_width=True)

with tab2:
    forecast_values = fit_holt_forecast(series_values, forecast_horizon)
    forecast_dates = pd.date_range(
        start=series_dates.iloc[-1] + pd.Timedelta(days=1),
        periods=forecast_horizon,
        freq="D",
    )

    error_margin = volatility * np.sqrt(np.arange(1, forecast_horizon + 1)) * 0.4
    upper_forecast = forecast_values + error_margin
    lower_forecast = forecast_values - error_margin

    fig_fore = go.Figure()
    fig_fore.add_trace(
        go.Scatter(
            x=series_dates,
            y=series_values,
            mode="lines",
            name="Historical",
            line=dict(color="#475569", width=2),
        )
    )
    fig_fore.add_trace(
        go.Scatter(
            x=forecast_dates,
            y=forecast_values,
            mode="lines+markers",
            name=f"{forecast_horizon}-Day Forecast",
            line=dict(color="#2563EB", width=3, dash="dash"),
            marker=dict(size=6, color="#2563EB"),
        )
    )
    fig_fore.add_trace(
        go.Scatter(
            x=forecast_dates,
            y=upper_forecast,
            line=dict(color="rgba(37,99,235,0)"),
            showlegend=False,
        )
    )
    fig_fore.add_trace(
        go.Scatter(
            x=forecast_dates,
            y=lower_forecast,
            fill="tonexty",
            fillcolor="rgba(37,99,235,0.14)",
            line=dict(color="rgba(37,99,235,0)"),
            name="Uncertainty Envelope",
        )
    )
    fig_fore.update_layout(
        title=f"Forward {forecast_horizon}-Day Projection: {selected_metric_label}",
        xaxis_title="Date",
        yaxis_title=selected_metric_label,
    )
    st.plotly_chart(style_fig(fig_fore, 420), use_container_width=True)

    forecast_table = pd.DataFrame(
        {
            "Date": forecast_dates.strftime("%Y-%m-%d"),
            f"Projected {selected_metric_label}": np.round(forecast_values, 2),
            "Lower Bound": np.round(lower_forecast, 2),
            "Upper Bound": np.round(upper_forecast, 2),
        }
    )
    st.dataframe(forecast_table, use_container_width=True, hide_index=True)

with tab3:
    holdout_n = min(14, max(3, len(series_values) // 5))
    train_vals = series_values[:-holdout_n]
    test_vals = series_values[-holdout_n:]
    test_dates = series_dates.iloc[-holdout_n:]

    backtest_pred = fit_holt_forecast(train_vals, holdout_n)

    mae = float(mean_absolute_error(test_vals, backtest_pred))
    rmse = float(np.sqrt(mean_squared_error(test_vals, backtest_pred)))
    safe_denom = np.where(test_vals != 0, test_vals, np.nan)
    mape = float(np.nanmean(np.abs((test_vals - backtest_pred) / safe_denom)) * 100)

    col_e1, col_e2, col_e3 = st.columns(3)
    col_e1.metric("Mean Absolute Error (MAE)", f"{mae:.2f}")
    col_e2.metric("Root Mean Squared Error (RMSE)", f"{rmse:.2f}")
    col_e3.metric("Mean Absolute % Error (MAPE)", f"{mape:.2f}%")

    fig_bt = go.Figure()
    fig_bt.add_trace(
        go.Scatter(
            x=test_dates,
            y=test_vals,
            mode="lines+markers",
            name="Actual Ground Truth",
            line=dict(color="#10B981", width=2.5),
        )
    )
    fig_bt.add_trace(
        go.Scatter(
            x=test_dates,
            y=backtest_pred,
            mode="lines+markers",
            name="Holt-Winters Prediction",
            line=dict(color="#2563EB", dash="dot", width=2.5),
        )
    )
    fig_bt.update_layout(
        title=f"Holdout Backtest (Last {holdout_n} Days): Actual vs Predicted",
        xaxis_title="Date",
        yaxis_title=selected_metric_label,
    )
    st.plotly_chart(style_fig(fig_bt, 380), use_container_width=True)

with tab4:
    st.markdown(
        """
        ### Time Series Pipeline Architecture
        - **Trend Smoothing:** Rolling moving average & 95% volatility bands separate short-term noise from structural climate signals.
        - **Forecasting Engine:** Holt's Linear Trend Exponential Smoothing (`trend="add"`) models both level and slope.
        - **Leakage-Free Backtesting:** Chronological holdout split evaluates out-of-sample MAE, RMSE, and MAPE.
        """
    )
    st.download_button(
        "Download Time Series Dataset (CSV)",
        data=df_calc.to_csv(index=False).encode("utf-8"),
        file_name="climate_timeseries.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.markdown(
    """
<div class="app-footer">
    <strong>Climate Time Series Forecasting Pipeline</strong> &bull; Engineered by <strong>Sohail Ahmed</strong> &bull;
    <a href="https://sohail.devsil.com" target="_blank" style="color:#2563EB;text-decoration:none;">sohail.devsil.com</a>
</div>
""",
    unsafe_allow_html=True,
)
