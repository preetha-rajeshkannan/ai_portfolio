from typing import Dict, Tuple

import numpy as np
import pandas as pd


def _compute_portfolio_perf(weights: np.ndarray, returns: pd.DataFrame, risk_free_rate: float = 0.02) -> Dict[str, float]:
    trading_days = 252
    mean_daily = returns.mean()
    cov_daily = returns.cov()
    port_return_daily = float(np.dot(weights, mean_daily))
    port_vol_daily = float(np.sqrt(np.dot(weights.T, np.dot(cov_daily, weights))))
    annual_return = (1 + port_return_daily) ** trading_days - 1
    annual_vol = port_vol_daily * np.sqrt(trading_days)
    sharpe = (annual_return - risk_free_rate) / annual_vol if annual_vol > 0 else 0.0
    return {"annual_return": annual_return, "annual_volatility": annual_vol, "sharpe_ratio": sharpe}


def suggest_portfolio_allocation(price_map: Dict[str, pd.DataFrame]) -> Tuple[Dict[str, float], Dict[str, float]]:
    # Try PyPortfolioOpt if available, otherwise use equal-weight fallback weighted by inverse volatility
    tickers = [t for t, df in price_map.items() if not df.empty]
    if len(tickers) == 0:
        return {}, {"annual_return": 0.0, "annual_volatility": 0.0, "sharpe_ratio": 0.0}

    # Build returns matrix
    ret_df = pd.DataFrame({t: (df['AdjClose' if 'AdjClose' in df.columns else 'Close'].pct_change()) for t, df in price_map.items()})
    ret_df = ret_df.dropna(how='any')
    if ret_df.empty:
        weights = np.array([1.0 / len(tickers)] * len(tickers))
        perf = _compute_portfolio_perf(weights, pd.DataFrame(np.zeros((10, len(tickers))), columns=tickers))
        return dict(zip(tickers, weights)), perf

    try:
        from pypfopt import expected_returns, risk_models
        from pypfopt.efficient_frontier import EfficientFrontier

        mu = expected_returns.mean_historical_return(ret_df.cumsum())  # approximate
        S = risk_models.sample_cov(ret_df.cumsum())
        ef = EfficientFrontier(mu, S)
        raw_weights = ef.max_sharpe()
        cleaned = ef.clean_weights()
        weights = np.array([cleaned.get(t, 0.0) for t in tickers])
        weights = weights / weights.sum() if weights.sum() > 0 else np.array([1.0 / len(tickers)] * len(tickers))
    except Exception:
        # Inverse-volatility weights fallback
        vols = ret_df.std()
        inv_vol = 1 / vols.replace(0, np.nan)
        inv_vol = inv_vol.fillna(inv_vol.mean())
        weights = inv_vol / inv_vol.sum()
        weights = weights.values

    perf = _compute_portfolio_perf(weights, ret_df)
    allocation = dict(zip(tickers, [float(w) for w in weights]))
    return allocation, perf


