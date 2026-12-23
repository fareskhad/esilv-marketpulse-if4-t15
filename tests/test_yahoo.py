# teste data/yahoo.py sans internet, avec un faux Yahoo
import pandas as pd
import pytest

from data import yahoo


class FakeTicker:
    def __init__(self, symbol, history):
        self.symbol = symbol
        self._history = history

    def history(self, period, interval, auto_adjust):
        return self._history


def fake_history():
    dates = pd.to_datetime(["2026-12-21", "2026-12-22"])
    return pd.DataFrame(
        {
            "Open": [60.0, 61.0],
            "High": [62.0, 63.0],
            "Low": [59.5, 60.5],
            "Close": [61.5, 62.5],
            "Volume": [1000, 1200],
        },
        index=dates,
    )


def test_fetch_prices_rows(monkeypatch):
    symbols = []

    def fake_ticker(symbol):
        symbols.append(symbol)
        return FakeTicker(symbol, fake_history())

    monkeypatch.setattr(yahoo.yf, "Ticker", fake_ticker)
    rows = yahoo.fetch_prices("TTE")

    assert symbols == ["TTE.PA"]
    assert len(rows) == 2
    assert rows[0] == {
        "date": "2026-12-21",
        "open": 60.0,
        "high": 62.0,
        "low": 59.5,
        "close": 61.5,
        "volume": 1000.0,
    }


def test_cac40_uses_fchi(monkeypatch):
    symbols = []

    def fake_ticker(symbol):
        symbols.append(symbol)
        return FakeTicker(symbol, fake_history())

    monkeypatch.setattr(yahoo.yf, "Ticker", fake_ticker)
    yahoo.fetch_prices("CAC40")

    assert symbols == ["^FCHI"]


def test_fetch_all_prices_has_three_series(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", lambda symbol: FakeTicker(symbol, fake_history()))
    prices = yahoo.fetch_all_prices()

    assert list(prices) == ["TTE", "BNP", "CAC40"]


def test_unknown_ticker():
    with pytest.raises(ValueError):
        yahoo.fetch_prices("AAPL")


def test_empty_history(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", lambda symbol: FakeTicker(symbol, pd.DataFrame()))
    with pytest.raises(ValueError):
        yahoo.fetch_prices("BNP")
