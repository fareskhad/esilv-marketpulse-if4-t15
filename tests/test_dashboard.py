# Teste le dashboard avec des prix inventés, sans appeler Yahoo.
from app import dashboard
from app.dashboard import build_figure, build_layout

PRICES = {
    "TTE": [
        {"date": "2026-12-01", "close": 50.0},
        {"date": "2026-12-02", "close": 60.0},
    ],
    "BNP": [
        {"date": "2026-12-01", "close": 70.0},
        {"date": "2026-12-02", "close": 63.0},
    ],
    "CAC40": [
        {"date": "2026-12-01", "close": 8000.0},
        {"date": "2026-12-02", "close": 8800.0},
    ],
}

# Le CAC 40 avait un jour supplémentaire, retiré lors de l'alignement.
REPORT = {
    "TTE": {"received": 2, "common": 2, "removed": []},
    "BNP": {"received": 2, "common": 2, "removed": []},
    "CAC40": {"received": 3, "common": 2, "removed": ["2026-11-30"]},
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

    # TotalEnergies passe de 50 à 60, donc 120 en base 100.
    assert round(figure.data[0].y[1], 2) == 120


def test_layout_has_the_components():
    text = str(build_layout())

    for component_id in [
        "period",
        "message",
        "period-text",
        "context-text",
        "kpis",
        "chart",
    ]:
        assert f"id='{component_id}'" in text


def test_kpis():
    # TotalEnergies : +20 %, BNP : -10 %, CAC 40 : +10 %.
    text = str(dashboard.build_kpis(PRICES))

    assert "TotalEnergies : +20.00 %, ecart avec le CAC 40 : +10.00 points" in text
    assert "BNP Paribas : -10.00 %, ecart avec le CAC 40 : -20.00 points" in text
    assert "CAC 40 : +10.00 %" in text


def test_context_text():
    text = dashboard.build_context_text(REPORT)

    assert "Fréquence journalière" in text
    assert "base 100, rendements en %, écarts en points" in text
    assert "2 jours communs, jours retirés à l'alignement : CAC 40 1." in text


def test_period_choice_reloads_the_data(monkeypatch):
    periods = []

    def fake_load_data(period):
        periods.append(period)
        return PRICES, REPORT

    monkeypatch.setattr(dashboard, "load_data", fake_load_data)
    figure, message, period_text, context_text, kpis = dashboard.update_dashboard("6mo")

    assert periods == ["6mo"]
    assert len(figure.data) == 3
    assert message == ""
    assert period_text == "Source : Yahoo Finance, du 2026-12-01 au 2026-12-02"
    assert "2 jours communs" in context_text
    assert len(kpis) == 3


def test_yahoo_failure_shows_a_message(monkeypatch):
    def broken_load_data(period):
        raise ValueError("Yahoo n'a renvoye aucune donnee pour BNP")

    monkeypatch.setattr(dashboard, "load_data", broken_load_data)
    figure, message, period_text, context_text, kpis = dashboard.update_dashboard("1y")

    assert len(figure.data) == 0
    assert "Données indisponibles" in message
    assert "BNP" in message
    assert period_text == ""
    assert context_text == ""
    assert kpis == []
