# teste le controle de qualite et le rapport d'alignement, sans appeler Yahoo
import pandas as pd
import pytest

from analytics.comparison import alignment_report
from data import yahoo
from data.quality import clean_rows


def test_invalid_prices_are_removed():
    rows = [
        {"date": "2026-12-01", "close": 50.0},
        {"date": "2026-12-02", "close": None},
        {"date": "2026-12-03", "close": float("nan")},
        {"date": "2026-12-04", "close": 0.0},
        {"date": "2026-12-05", "close": -3.0},
        {"date": "2026-12-08", "close": 52.0},
    ]

    cleaned = clean_rows(rows, "TTE")

    assert [row["date"] for row in cleaned] == ["2026-12-01", "2026-12-08"]


def test_dates_are_sorted_and_first_duplicate_is_kept():
    rows = [
        {"date": "2026-12-03", "close": 60.0},
        {"date": "2026-12-01", "close": 50.0},
        {"date": "2026-12-03", "close": 99.0},
    ]

    cleaned = clean_rows(rows, "TTE")

    assert cleaned == [
        {"date": "2026-12-01", "close": 50.0},
        {"date": "2026-12-03", "close": 60.0},
    ]


def test_less_than_two_valid_days():
    rows = [{"date": "2026-12-01", "close": 50.0}, {"date": "2026-12-02", "close": 0.0}]

    with pytest.raises(ValueError, match="BNP"):
        clean_rows(rows, "BNP")


def test_alignment_report():
    # l'action a 3 jours, le CAC 40 n'a pas cote le 2 decembre
    series = {
        "TTE": [
            {"date": "2026-12-01", "close": 50.0},
            {"date": "2026-12-02", "close": 55.0},
            {"date": "2026-12-03", "close": 60.0},
        ],
        "CAC40": [
            {"date": "2026-12-01", "close": 8000.0},
            {"date": "2026-12-03", "close": 8400.0},
        ],
    }

    report = alignment_report(series)

    assert report["TTE"] == {"received": 3, "common": 2, "removed": ["2026-12-02"]}
    assert report["CAC40"] == {"received": 2, "common": 2, "removed": []}


class FakeTicker:
    def __init__(self, symbol):
        self.symbol = symbol

    def history(self, period, interval, auto_adjust):
        dates = pd.to_datetime(["2026-12-01", "2026-12-02", "2026-12-03"])
        closes = [50.0, float("nan"), 60.0]
        return pd.DataFrame(
            {"Open": closes, "High": closes, "Low": closes, "Close": closes, "Volume": [1, 1, 1]},
            index=dates,
        )


def test_yahoo_rows_are_cleaned(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)

    rows = yahoo.fetch_prices("TTE")

    assert [row["date"] for row in rows] == ["2026-12-01", "2026-12-03"]
