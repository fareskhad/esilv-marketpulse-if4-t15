# teste le decoupage des periodes et le chargement unique, sans appeler Yahoo
from datetime import date

import pytest

from app import dashboard
from data.periods import months_before, slice_period


def make_rows(dates):
    rows = []
    for i, day in enumerate(dates):
        rows.append({"date": day, "close": 100.0 + i})
    return rows


def test_months_before():
    assert months_before(date(2026, 12, 24), 1) == date(2026, 11, 24)
    assert months_before(date(2026, 12, 24), 6) == date(2026, 6, 24)
    assert months_before(date(2026, 12, 24), 12) == date(2025, 12, 24)
    # le 31 mars moins un mois tombe le dernier jour de fevrier
    assert months_before(date(2026, 3, 31), 1) == date(2026, 2, 28)


def test_slice_period_keeps_the_last_month():
    dates = ["2026-10-20", "2026-11-23", "2026-11-24", "2026-12-10", "2026-12-24"]
    prices = {"TTE": make_rows(dates), "CAC40": make_rows(dates)}

    sliced = slice_period(prices, "1mo")

    # le mois va du 24 novembre au 24 decembre, bornes comprises
    for ticker in ["TTE", "CAC40"]:
        kept = []
        for row in sliced[ticker]:
            kept.append(row["date"])
        assert kept == ["2026-11-24", "2026-12-10", "2026-12-24"]


def test_unknown_period():
    prices = {"TTE": make_rows(["2026-12-24"])}

    with pytest.raises(ValueError):
        slice_period(prices, "5y")


def test_yahoo_is_called_only_once(monkeypatch):
    dates = []
    for month in range(1, 13):
        dates.append(f"2026-{month:02d}-15")
    calls = []

    def fake_fetch_all_prices(period):
        calls.append(period)
        return {"TTE": make_rows(dates), "BNP": make_rows(dates), "CAC40": make_rows(dates)}

    monkeypatch.setattr(dashboard, "fetch_all_prices", fake_fetch_all_prices)
    monkeypatch.setattr(dashboard, "CACHE", {})

    one_year, _ = dashboard.load_data("1y")
    six_months, _ = dashboard.load_data("6mo")
    one_month, _ = dashboard.load_data("1mo")

    assert calls == ["1y"]
    assert len(one_year["TTE"]) == 12
    # du 15 juin au 15 decembre : 7 jours mensuels
    assert len(six_months["TTE"]) == 7
    assert len(one_month["TTE"]) == 2
