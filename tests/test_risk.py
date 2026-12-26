# teste les indicateurs de risque sur des exemples faits a la main
import math

import pytest

from analytics.risk import (
    annual_volatility,
    correlation,
    daily_returns,
    drawdown_series,
    max_drawdown,
)


def make_rows(closes):
    rows = []
    for i, close in enumerate(closes):
        rows.append({"date": f"2026-12-{i + 1:02d}", "close": close})
    return rows


def test_daily_returns():
    # 100 -> 110 : +10 %, puis 110 -> 99 : -10 %
    returns = daily_returns(make_rows([100.0, 110.0, 99.0]))

    assert round(returns[0], 4) == 0.10
    assert round(returns[1], 4) == -0.10


def test_annual_volatility():
    # rendements +10 % et -10 % : ecart-type racine(0,02), puis multiplie par racine(252)
    expected = math.sqrt(0.02) * math.sqrt(252) * 100

    volatility = annual_volatility(make_rows([100.0, 110.0, 99.0]))

    assert round(volatility, 4) == round(expected, 4)


def test_volatility_needs_three_days():
    with pytest.raises(ValueError):
        annual_volatility(make_rows([100.0, 110.0]))


def test_max_drawdown():
    # plus haut a 120, puis chute a 90 : -25 %. La baisse de 130 a 117 (-10 %) est plus petite
    drawdown = max_drawdown(make_rows([100.0, 120.0, 90.0, 130.0, 117.0]))

    assert round(drawdown, 2) == -25


def test_no_drawdown_when_prices_only_rise():
    assert max_drawdown(make_rows([100.0, 101.0, 105.0])) == 0


def test_correlation():
    # l'indice fait +10 %, -10 %, +10 %
    index = make_rows([100.0, 110.0, 99.0, 108.9])
    # cette action fait le double chaque jour : correlation 1
    same_way = make_rows([50.0, 60.0, 48.0, 57.6])
    # celle-ci fait l'inverse : correlation -1
    opposite = make_rows([100.0, 90.0, 99.0, 89.1])

    assert round(correlation(same_way, index), 4) == 1
    assert round(correlation(opposite, index), 4) == -1


def test_drawdown_series():
    # 100, 120, 90, 130 : 0 %, 0 %, -25 %, 0 %.
    values = drawdown_series(make_rows([100.0, 120.0, 90.0, 130.0]))
    rounded = [round(point["value"], 2) for point in values]

    assert rounded == [0, 0, -25, 0]
    assert values[2]["date"] == "2026-12-03"
