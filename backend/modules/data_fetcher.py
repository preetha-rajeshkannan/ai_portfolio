import functools
from typing import Dict, List

import pandas as pd
import yfinance as yf


@functools.lru_cache(maxsize=256)
def fetch_price_history(ticker: str, start: str, end: str) -> pd.DataFrame:
    ticker = ticker.upper().strip()
    data = yf.download(ticker, start=start, end=end, progress=False, auto_adjust=True)
    if not isinstance(data, pd.DataFrame) or data.empty:
        return pd.DataFrame()
    data = data.rename(columns={"Adj Close": "AdjClose"})
    return data


def fetch_multiple_price_history(tickers: List[str], start: str, end: str) -> Dict[str, pd.DataFrame]:
    results: Dict[str, pd.DataFrame] = {}
    if not tickers:
        return results
    data = yf.download(tickers, start=start, end=end, progress=False, auto_adjust=True, group_by='ticker')
    if isinstance(data.columns, pd.MultiIndex):
        for t in tickers:
            if t in data.columns.levels[0]:
                df = data[t].copy()
                df = df.rename(columns={"Adj Close": "AdjClose"})
                results[t] = df.dropna(how='all')
    else:
        # Single ticker fallback
        t = tickers[0]
        df = data.rename(columns={"Adj Close": "AdjClose"}) if isinstance(data, pd.DataFrame) else pd.DataFrame()
        results[t] = df
    return results


