# Dashboard Dash : TotalEnergies et BNP Paribas face au CAC 40.
import sys
from pathlib import Path

# Permet de lancer le fichier depuis la racine du projet.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import plotly.graph_objects as go  # noqa: E402
from dash import Dash, Input, Output, dcc, html  # noqa: E402

from analytics.comparison import (  # noqa: E402
    align_series,
    alignment_report,
    base_100,
    spread,
    total_return,
)
from data.yahoo import fetch_all_prices  # noqa: E402

NAMES = {
    "TTE": "TotalEnergies",
    "BNP": "BNP Paribas",
    "CAC40": "CAC 40",
}

# Valeur utilisée par Yahoo Finance et texte affiché dans le menu.
PERIODS = {"1mo": "1 mois", "6mo": "6 mois", "1y": "1 an"}


def load_data(period="1y"):
    raw = fetch_all_prices(period=period)
    return align_series(raw), alignment_report(raw)


def build_figure(prices):
    figure = go.Figure()

    for ticker, rows in prices.items():
        dates = []
        values = []

        for point in base_100(rows):
            dates.append(point["date"])
            values.append(point["value"])

        figure.add_trace(go.Scatter(x=dates, y=values, mode="lines", name=NAMES[ticker]))

    figure.update_layout(xaxis_title="Date", yaxis_title="Base 100")
    return figure


def build_period_text(prices):
    first_date = prices["CAC40"][0]["date"]
    last_date = prices["CAC40"][-1]["date"]
    return f"Source : Yahoo Finance, du {first_date} au {last_date}"


def build_context_text(report):
    removed = []

    for ticker, info in report.items():
        if len(info["removed"]) > 0:
            removed.append(f"{NAMES[ticker]} {len(info['removed'])}")

    if len(removed) == 0:
        removed_text = "aucun"
    else:
        removed_text = ", ".join(removed)

    return (
        "Fréquence journalière, prix de clôture non ajustés. "
        "Courbes en base 100, rendements en %, écarts en points. "
        f"{report['CAC40']['common']} jours communs, "
        f"jours retirés à l'alignement : {removed_text}."
    )


def build_error_text(error):
    return (
        f"Données indisponibles : {error}. "
        "Vérifie la connexion internet, puis choisis à nouveau une période."
    )


def build_kpis(prices):
    kpis = []

    for ticker in ["TTE", "BNP"]:
        stock_return = total_return(prices[ticker])
        gap = spread(prices[ticker], prices["CAC40"])
        text = f"{NAMES[ticker]} : {stock_return:+.2f} %, ecart avec le CAC 40 : {gap:+.2f} points"
        kpis.append(html.P(text))

    kpis.append(html.P(f"CAC 40 : {total_return(prices['CAC40']):+.2f} %"))
    return kpis


def build_layout():
    options = []
    for value, label in PERIODS.items():
        options.append({"label": label, "value": value})

    return html.Div(
        [
            html.H1("MarketPulse : TotalEnergies et BNP Paribas face au CAC 40"),
            dcc.Dropdown(id="period", options=options, value="1y", clearable=False),
            html.P(id="message", style={"color": "#b00020", "fontWeight": "bold"}),
            html.P(id="period-text"),
            html.P(id="context-text"),
            html.Div(id="kpis"),
            dcc.Graph(id="chart"),
        ]
    )


app = Dash(__name__)
app.layout = build_layout()


# Recharge les prix et actualise l'affichage lorsque la période change.
@app.callback(
    Output("chart", "figure"),
    Output("message", "children"),
    Output("period-text", "children"),
    Output("context-text", "children"),
    Output("kpis", "children"),
    Input("period", "value"),
)
def update_dashboard(period):
    try:
        prices, report = load_data(period)
    except Exception as error:
        return go.Figure(), build_error_text(error), "", "", []

    return (
        build_figure(prices),
        "",
        build_period_text(prices),
        build_context_text(report),
        build_kpis(prices),
    )


if __name__ == "__main__":
    app.run(debug=False)
