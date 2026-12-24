# Teste toute la chaîne sans Internet : faux Yahoo, alignement et calculs.
import pandas as pd

from analytics.comparison import align_series, base_100, spread, total_return
from data import yahoo

# Le CAC 40 n'a volontairement pas de cours le 2 décembre.
FAKE_CLOSES = {
    "TTE.PA": {
        "2026-12-01": 50.0,
        "2026-12-02": 55.0,
        "2026-12-03": 60.0,
    },
    "BNP.PA": {
        "2026-12-01": 80.0,
        "2026-12-02": 76.0,
        "2026-12-03": 72.0,
    },
    "^FCHI": {
        "2026-12-01": 8000.0,
        "2026-12-03": 8400.0,
    },
}


class FakeTicker:
    def __init__(self, symbol):
        self.symbol = symbol

    def history(self, period, interval, auto_adjust):
        closes = FAKE_CLOSES[self.symbol]
        dates = pd.to_datetime(list(closes))
        values = list(closes.values())

        return pd.DataFrame(
            {
                "Open": values,
                "High": values,
                "Low": values,
                "Close": values,
                "Volume": [1000] * len(values),
            },
            index=dates,
        )


def load_fake_prices(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)
    return align_series(yahoo.fetch_all_prices())


def test_missing_day_is_removed(monkeypatch):
    prices = load_fake_prices(monkeypatch)

    for ticker in ["TTE", "BNP", "CAC40"]:
        assert len(prices[ticker]) == 2
        assert prices[ticker][0]["date"] == "2026-12-01"
        assert prices[ticker][1]["date"] == "2026-12-03"


def test_returns(monkeypatch):
    prices = load_fake_prices(monkeypatch)

    # 50 -> 60 : +20 % ; 80 -> 72 : -10 % ; 8000 -> 8400 : +5 %.
    assert round(total_return(prices["TTE"]), 2) == 20
    assert round(total_return(prices["BNP"]), 2) == -10
    assert round(total_return(prices["CAC40"]), 2) == 5


def test_spread_with_the_cac40(monkeypatch):
    prices = load_fake_prices(monkeypatch)

    # Écart avec le CAC 40 : +15 points pour TTE et -15 pour BNP.
    assert round(spread(prices["TTE"], prices["CAC40"]), 2) == 15
    assert round(spread(prices["BNP"], prices["CAC40"]), 2) == -15


def test_base_100_last_values(monkeypatch):
    prices = load_fake_prices(monkeypatch)

    assert round(base_100(prices["TTE"])[-1]["value"], 2) == 120
    assert round(base_100(prices["BNP"])[-1]["value"], 2) == 90
    assert round(base_100(prices["CAC40"])[-1]["value"], 2) == 105
