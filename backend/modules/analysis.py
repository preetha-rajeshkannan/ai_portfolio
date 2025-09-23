from typing import Dict

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def compute_returns(price_history: pd.DataFrame) -> pd.Series:
    col = 'AdjClose' if 'AdjClose' in price_history.columns else 'Close'
    returns = price_history[col].pct_change().dropna()
    return returns


def compute_risk_metrics(returns: pd.Series, risk_free_rate: float = 0.02) -> Dict[str, float]:
    if len(returns) == 0:
        return {"annual_return": 0.0, "annual_volatility": 0.0, "sharpe_ratio": 0.0}
    mean_daily = returns.mean()
    vol_daily = returns.std(ddof=1)
    trading_days = 252
    annual_return = (1 + mean_daily) ** trading_days - 1
    annual_vol = vol_daily * np.sqrt(trading_days)
    excess = annual_return - risk_free_rate
    sharpe = excess / annual_vol if annual_vol > 0 else 0.0
    return {"annual_return": float(annual_return), "annual_volatility": float(annual_vol), "sharpe_ratio": float(sharpe)}


def plot_price_series(price_history: pd.DataFrame, title: str = "Price"):
    col = 'AdjClose' if 'AdjClose' in price_history.columns else 'Close'
    fig = px.line(price_history.reset_index(), x=price_history.index.name or 'Date', y=col, title=title)
    fig.update_layout(height=400, legend_title_text='')
    return fig


def plot_multiple_prices(price_map: Dict[str, pd.DataFrame], title: str = "Prices"):
    fig = go.Figure()
    for sym, df in price_map.items():
        col = 'AdjClose' if 'AdjClose' in df.columns else 'Close'
        fig.add_trace(go.Scatter(x=df.index, y=df[col], mode='lines', name=sym))
    fig.update_layout(title=title, height=420)
    return fig


def plot_return_distribution(returns: pd.Series, title: str = "Return Distribution"):
    fig = px.histogram(returns, nbins=50, title=title, opacity=0.8)
    fig.update_layout(height=350)
    return fig


