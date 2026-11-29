"""Descriptive account-volatility comparison; never changes a registered verdict."""
import numpy as np
import pandas as pd

from . import simulate


def compare(strategy: pd.Series, index: pd.Series) -> dict:
    pair = pd.concat([strategy.rename("strategy"), index.rename("index")], axis=1).dropna()
    note = ("Retrospective equal account volatility, including cash days. Fraction is fitted to this sample, "
            "not a live allocation. Cash earns zero; no financing or benchmark rebalancing costs. "
            "Registered Lead verdicts retain their original benchmark.")
    if len(pair) < 2 or not np.isfinite(pair.to_numpy()).all():
        return {"status": "unavailable", "note": note}
    vol, index_vol = pair.std(ddof=1)
    if index_vol <= 0:
        return {"status": "unavailable", "note": note}
    fraction = float(vol / index_vol)
    matched = pair["index"] * fraction
    if (matched <= -1).any():
        return {"status": "unavailable", "note": note}
    return {"status": "ok", "fraction": fraction, "sessions": len(pair),
            "strategy_annual_volatility": float(vol * np.sqrt(252)),
            "benchmark_annual_volatility": float(matched.std(ddof=1) * np.sqrt(252)),
            "strategy": simulate.summary(pair["strategy"]), "benchmark": simulate.summary(matched), "note": note}


def evaluate(frame, trades, mask, mode, cfg):
    daily, _ = simulate.daily_returns(frame, trades, mode, cfg, mask)
    index = frame["close"].pct_change().fillna(0.0).reindex(daily.index)
    return compare(daily, index)
