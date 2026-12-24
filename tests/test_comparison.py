# exemple calcule a la main
# action : 50 -> 55 -> 60, indice : 100 -> 110 (il manque le 2e jour)
import pytest

from analytics.comparison import align_series, base_100, spread, total_return

STOCK = [
    {"date": "2026-12-01", "close": 50.0},
    {"date": "2026-12-02", "close": 55.0},
    {"date": "2026-12-03", "close": 60.0},
]
INDEX = [
    {"date": "2026-12-01", "close": 100.0},
    {"date": "2026-12-03", "close": 110.0},
]


def test_align_keeps_common_dates():
    aligned = align_series({"TTE": STOCK, "CAC40": INDEX})

    assert len(aligned["TTE"]) == len(aligned["CAC40"]) == 2
    assert aligned["TTE"][1]["date"] == "2026-12-03"


def test_base_100_starts_at_100():
    values = base_100(STOCK)

    assert values[0]["value"] == 100
    assert round(values[2]["value"], 2) == 120


def test_total_return():
    assert round(total_return(STOCK), 2) == 20
    assert round(total_return(INDEX), 2) == 10


def test_spread_is_stock_minus_index():
    aligned = align_series({"TTE": STOCK, "CAC40": INDEX})

    # 20 % pour l'action, 10 % pour l'indice, donc 10 points d'ecart
    assert round(spread(aligned["TTE"], aligned["CAC40"]), 2) == 10


def test_empty_series():
    with pytest.raises(ValueError):
        align_series({"TTE": [], "CAC40": INDEX})
    with pytest.raises(ValueError):
        base_100([])
    with pytest.raises(ValueError):
        total_return([])


def test_no_common_date():
    other = [{"date": "2026-11-30", "close": 100.0}]
    with pytest.raises(ValueError):
        align_series({"TTE": STOCK, "CAC40": other})
