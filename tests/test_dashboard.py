# teste le dashboard avec des prix inventes, sans appeler Yahoo
from app import dashboard
from app.dashboard import build_figure, build_layout

PRICES = {
    "TTE": [{"date": "2026-12-01", "close": 50.0}, {"date": "2026-12-02", "close": 60.0}],
    "BNP": [{"date": "2026-12-01", "close": 70.0}, {"date": "2026-12-02", "close": 63.0}],
    "CAC40": [{"date": "2026-12-01", "close": 8000.0}, {"date": "2026-12-02", "close": 8800.0}],
}


def test_figure_has_three_lines():
    figure = build_figure(PRICES)

    names = []
    for trace in figure.data:
        names.append(trace.name)
    assert names == ["TotalEnergies", "BNP Paribas", "CAC 40"]


def test_lines_start_at_100():
    figure = build_figure(PRICES)

    for trace in figure.data:
        assert trace.y[0] == 100
    # TotalEnergies passe de 50 a 60, donc 120 en base 100
    assert round(figure.data[0].y[1], 2) == 120


def test_layout_shows_the_period():
    layout = build_layout(PRICES)

    assert "du 2026-12-01 au 2026-12-02" in str(layout)


def test_kpis():
    # TotalEnergies : +20 %, BNP : -10 %, CAC 40 : +10 %.
    text = str(dashboard.build_kpis(PRICES))

    assert "TotalEnergies : +20.00 %, ecart avec le CAC 40 : +10.00 points" in text
    assert "BNP Paribas : -10.00 %, ecart avec le CAC 40 : -20.00 points" in text
    assert "CAC 40 : +10.00 %" in text


def test_period_choice_reloads_the_prices(monkeypatch):
    periods = []

    def fake_load_prices(period):
        periods.append(period)
        return PRICES

    monkeypatch.setattr(dashboard, "load_prices", fake_load_prices)
    figure, period_text, kpis = dashboard.update_dashboard("6mo")

    assert periods == ["6mo"]
    assert len(figure.data) == 3
    assert period_text == "Source : Yahoo Finance, du 2026-12-01 au 2026-12-02"
    assert len(kpis) == 3
