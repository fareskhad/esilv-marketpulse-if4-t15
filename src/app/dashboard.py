# Dashboard Dash : TotalEnergies et BNP Paribas face au CAC 40.
import sys
from pathlib import Path

# Permet de lancer le fichier depuis la racine du projet.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import plotly.graph_objects as go  # noqa: E402
from dash import Dash, Input, Output, dcc, html  # noqa: E402

from analytics.comparison import align_series, base_100, spread, total_return  # noqa: E402
from data.yahoo import fetch_all_prices  # noqa: E402

NAMES = {
    "TTE": "TotalEnergies",
    "BNP": "BNP Paribas",
    "CAC40": "CAC 40",
}

# Valeur utilisée par Yahoo Finance et texte affiché dans le menu.
PERIODS = {"1mo": "1 mois", "6mo": "6 mois", "1y": "1 an"}


def load_prices(period="1y"):
    return align_series(fetch_all_prices(period=period))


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


def build_kpis(prices):
    kpis = []

    for ticker in ["TTE", "BNP"]:
        stock_return = total_return(prices[ticker])
        gap = spread(prices[ticker], prices["CAC40"])
        text = f"{NAMES[ticker]} : {stock_return:+.2f} %, ecart avec le CAC 40 : {gap:+.2f} points"
        kpis.append(html.P(text))

    kpis.append(html.P(f"CAC 40 : {total_return(prices['CAC40']):+.2f} %"))
    return kpis


def build_layout(prices):
    options = []
    for value, label in PERIODS.items():
        options.append({"label": label, "value": value})

    return html.Div(
        [
            html.H1("MarketPulse : TotalEnergies et BNP Paribas face au CAC 40"),
            dcc.Dropdown(id="period", options=options, value="1y", clearable=False),
            html.P(build_period_text(prices), id="period-text"),
            html.Div(build_kpis(prices), id="kpis"),
            dcc.Graph(id="chart", figure=build_figure(prices)),
        ]
    )


app = Dash(__name__)


# Recharge les prix et actualise l'affichage lorsque la période change.
@app.callback(
    Output("chart", "figure"),
    Output("period-text", "children"),
    Output("kpis", "children"),
    Input("period", "value"),
)
def update_dashboard(period):
    prices = load_prices(period)
    return build_figure(prices), build_period_text(prices), build_kpis(prices)


if __name__ == "__main__":
    app.layout = build_layout(load_prices())
    app.run(debug=False)
