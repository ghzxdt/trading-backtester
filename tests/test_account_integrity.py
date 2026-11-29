import tempfile
import unittest
from pathlib import Path

import pandas as pd

from backtester import account_comparison, ledger, registry

CFG = {"development": {"start": "2010-01-01", "end": None},
       "holdout": {"start": "1993-01-01", "end": "2009-12-31"},
       "costs_round_trip_bps": {"etf": 2}, "verdict_cost": "etf"}


class AccountIntegrityTests(unittest.TestCase):
    def test_holdout_does_not_observe_a_january_outcome(self):
        import run_studies
        frame = pd.DataFrame({"close": [100, 101, 900], "open": [100, 101, 900]},
                             index=pd.to_datetime(["2009-12-30", "2009-12-31", "2010-01-04"]))
        returns = run_studies.bounded_forward(frame, 1, "2009-12-31")
        self.assertAlmostEqual(returns.iloc[0], .01)
        self.assertTrue(pd.isna(returns.iloc[1]))

    def test_equal_volatility_includes_cash_days(self):
        index = pd.Series([.01, -.02, .015, .006, -.013, .025] * 20)
        strategy = index.copy()
        strategy.iloc[10:] = 0
        result = account_comparison.compare(strategy, index)
        self.assertAlmostEqual(result["strategy_annual_volatility"], result["benchmark_annual_volatility"], places=13)
        self.assertNotAlmostEqual(result["fraction"], 10 / len(index), places=3)
        self.assertEqual(result["sessions"], len(index))
        cash = account_comparison.compare(index * 0, index)
        self.assertEqual((cash["fraction"], cash["benchmark"]["cagr"]), (0, 0))
        self.assertEqual(account_comparison.compare(index, index * 0)["status"], "unavailable")

    def test_changed_cost_or_method_never_reuses_or_recomputes_holdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "holdout_ledger.jsonl"
            first = ledger.HoldoutLedger(path)
            first.configure(CFG, 11, 2000, "trade-holdout-v2")
            ledger.holdout_result(first, True, "key", True, lambda: {"result": 1})
            first.commit("time", "code", "data", 11, 2000)
            before = path.read_bytes()
            for cfg, method in [({**CFG, "costs_round_trip_bps": {"etf": 5}}, "trade-holdout-v2"),
                                (CFG, "different-method")]:
                second = ledger.HoldoutLedger(path)
                second.configure(cfg, 11, 2000, method)
                with self.assertRaisesRegex(ValueError, "settings changed"):
                    ledger.holdout_result(second, True, "key", True, lambda: self.fail("must not recompute"))
            self.assertEqual(path.read_bytes(), before)

    def test_legacy_identity_is_recovered_without_changing_the_journal(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "holdout_ledger.jsonl"
            stamp = {"run_at": "old", "code": "c", "data": "d"}
            registry.append(path, {**stamp, "seed": 11, "draws": 2000, "entries": {"key": {"value": 1}}})
            registry.append(path.with_name("trials.jsonl"), {**stamp, "kind": "trade_simulation", "method": 2,
                                                          "settings": CFG})
            before = path.read_bytes()
            reader = ledger.HoldoutLedger(path)
            reader.configure(CFG, 11, 2000, "trade-holdout-v2")
            self.assertEqual(reader.get("key"), {"value": 1})
            reader.configure(CFG, 11, 2000, "different-method")
            with self.assertRaises(ValueError):
                reader.get("key")
            self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
