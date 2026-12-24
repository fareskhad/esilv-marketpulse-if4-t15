# dashboard Dash : TotalEnergies et BNP Paribas face au CAC 40, en base 100
import sys
from pathlib import Path

# pour pouvoir lancer "python src/app/dashboard.py" depuis la racine du projet
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import plotly.graph_objects as go  # noqa: E402
from dash import Dash, dcc, html  # noqa: E402

from analytics.comparison import align_series, base_100  # noqa: E402
from data.yahoo import fetch_all_prices  # noqa: E402

NAMES = {"TTE": "TotalEnergies", "BNP": "BNP Paribas", "CAC40": "CAC 40"}


def load_prices(period="1y"):
    return align_series(fetch_all_prices(period=period))


# une courbe par serie, toutes en base 100 pour pouvoir les comparer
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


def build_layout(prices):
    first_date = prices["CAC40"][0]["date"]
    last_date = prices["CAC40"][-1]["date"]
    return html.Div(
        [
            html.H1("MarketPulse : TotalEnergies et BNP Paribas face au CAC 40"),
            html.P(f"Source : Yahoo Finance, du {first_date} au {last_date}"),
            dcc.Graph(figure=build_figure(prices)),
        ]
    )


if __name__ == "__main__":
    app = Dash(__name__)
    app.layout = build_layout(load_prices())
    app.run(debug=False)
