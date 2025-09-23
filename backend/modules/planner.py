from typing import Dict, List, Tuple


RISK_ALLOCATION = {
    "low": {"equities": 0.40, "bonds": 0.50, "cash": 0.10},
    "medium": {"equities": 0.60, "bonds": 0.30, "cash": 0.10},
    "high": {"equities": 0.80, "bonds": 0.15, "cash": 0.05},
}

ETF_SUGGESTIONS = {
    "equities": [
        {"ticker": "VTI", "name": "Total US Stock Market"},
        {"ticker": "VXUS", "name": "Total Intl Stock Market"},
    ],
    "bonds": [
        {"ticker": "BND", "name": "Total US Bond Market"},
        {"ticker": "BNDX", "name": "Total Intl Bond (Hedged)"},
    ],
    "cash": [
        {"ticker": "BIL", "name": "1-3 Month T-Bill"},
        {"ticker": "SGOV", "name": "Short-term Treasury"},
    ],
}


def plan_portfolio(
    monthly_income: float,
    monthly_commitments: Dict[str, float],
    risk_level: str,
    emergency_months: int = 3,
) -> Dict:
    risk_key = (risk_level or "medium").lower()
    if risk_key not in RISK_ALLOCATION:
        risk_key = "medium"

    total_commitments = sum(max(0.0, v) for v in monthly_commitments.values())
    monthly_surplus = max(0.0, monthly_income - total_commitments)

    emergency_fund_target = emergency_months * max(0.0, total_commitments)
    annual_investable = monthly_surplus * 12.0

    alloc = RISK_ALLOCATION[risk_key]

    allocation_amounts = {
        k: round(annual_investable * w, 2) for k, w in alloc.items()
    }

    suggested_etfs: List[Dict[str, str]] = []
    for bucket, amount in allocation_amounts.items():
        for etf in ETF_SUGGESTIONS.get(bucket, []):
            suggested_etfs.append({"bucket": bucket, "ticker": etf["ticker"], "name": etf["name"], "allocated_usd": amount / max(1, len(ETF_SUGGESTIONS.get(bucket, [])))})

    return {
        "monthly_income": monthly_income,
        "monthly_commitments": monthly_commitments,
        "monthly_surplus": monthly_surplus,
        "emergency_fund_target": emergency_fund_target,
        "annual_investable": annual_investable,
        "risk_level": risk_key,
        "allocation_weights": alloc,
        "allocation_amounts": allocation_amounts,
        "suggested_etfs": suggested_etfs,
    }


