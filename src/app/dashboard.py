# Dashboard Dash : TotalEnergies et BNP Paribas face au CAC 40.
import os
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
from analytics.risk import annual_volatility, correlation, drawdown_series, max_drawdown  # noqa: E402
from data.periods import slice_period  # noqa: E402
from data.sample import load_sample_info, load_sample_prices  # noqa: E402
from data.yahoo import fetch_all_prices  # noqa: E402

NAMES = {
    "TTE": "TotalEnergies",
    "BNP": "BNP Paribas",
    "CAC40": "CAC 40",
}

# Valeur utilisée par Yahoo Finance et texte affiché dans le menu.
PERIODS = {"1mo": "1 mois", "6mo": "6 mois", "1y": "1 an"}

METRICS = {"base100": "Base 100", "drawdown": "Drawdown (%)"}
# "yahoo" par défaut, "sample" pour l'échantillon hors ligne (scripts/run_dashboard.sh --sample).
SOURCE = os.environ.get("MARKETPULSE_SOURCE", "yahoo")

# Les prix d'un an, téléchargés une seule fois puis gardés en mémoire.
CACHE = {}


def load_all_prices():
    if SOURCE == "sample":
        return load_sample_prices()
    return fetch_all_prices(period="1y")


def load_data(period="1y"):
    if "prices" not in CACHE:
        CACHE["prices"] = load_all_prices()
    raw = slice_period(CACHE["prices"], period)
    return align_series(raw), alignment_report(raw)


def build_figure(prices, metric="base100"):
    figure = go.Figure()

    for ticker, rows in prices.items():
        dates = []
        values = []

        if metric == "drawdown":
            points = drawdown_series(rows)
        else:
            points = base_100(rows)

        for point in points:
            dates.append(point["date"])
            values.append(point["value"])

        figure.add_trace(go.Scatter(x=dates, y=values, mode="lines", name=NAMES[ticker]))

    figure.update_layout(
        xaxis_title="Date",
        yaxis_title=METRICS[metric],
    )
    return figure


def build_period_text(prices):
    first_date = prices["CAC40"][0]["date"]
    last_date = prices["CAC40"][-1]["date"]
    if SOURCE == "sample":
        source = "échantillon hors ligne de Yahoo Finance"
    else:
        source = "Yahoo Finance"
    return f"Source : {source}, du {first_date} au {last_date}"


# Bandeau affiché seulement en mode hors ligne, pour ne jamais confondre avec des données LIVE.
def build_source_banner():
    if SOURCE != "sample":
        return ""
    info = load_sample_info()
    return (
        f"Mode hors ligne : données d'exemple enregistrées le {info['extracted_on']} "
        f"depuis {info['source']}, pas des données LIVE."
    )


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
        "Unités : base 100, rendements en %, écarts en points ; drawdown en %. "
        f"{report['CAC40']['common']} jours communs, "
        f"jours retirés à l'alignement : {removed_text}."
    )


def build_error_text(error):
    return (
        f"Données indisponibles : {error}. "
        "Vérifie la connexion internet, puis choisis à nouveau une période."
    )


# Une ligne par série : rendement, écart avec le CAC 40, volatilité, drawdown et corrélation.
def build_kpi_table(prices):
    index_rows = prices["CAC40"]
    header = [
        "Série",
        "Rendement",
        "Écart avec le CAC 40",
        "Volatilité annualisée",
        "Drawdown maximum",
        "Corrélation avec le CAC 40",
    ]
    lines = []
    for ticker, rows in prices.items():
        if ticker == "CAC40":
            gap = "référence"
            corr = "référence"
        else:
            gap = f"{spread(rows, index_rows):+.2f} points"
            corr = f"{correlation(rows, index_rows):.2f}"
        lines.append(
            [
                NAMES[ticker],
                f"{total_return(rows):+.2f} %",
                gap,
                f"{annual_volatility(rows):.2f} %",
                f"{max_drawdown(rows):.2f} %",
                corr,
            ]
        )

    cell_style = {"border": "1px solid #ccc", "padding": "6px 12px"}
    header_cells = []
    for title in header:
        header_cells.append(html.Th(title, style=cell_style))
    table_rows = [html.Tr(header_cells)]
    for line in lines:
        cells = []
        for value in line:
            cells.append(html.Td(value, style=cell_style))
        table_rows.append(html.Tr(cells))

    return html.Table(table_rows, style={"borderCollapse": "collapse", "margin": "12px 0"})


def build_layout():
    options = []
    for value, label in PERIODS.items():
        options.append({"label": label, "value": value})
    metric_options = []
    for value, label in METRICS.items():
        metric_options.append({"label": " " + label + "   ", "value": value})

    return html.Div(
        [
            html.H1("MarketPulse : TotalEnergies et BNP Paribas face au CAC 40"),
            html.P(
                build_source_banner(),
                id="source-banner",
                style={"color": "#b35c00", "fontWeight": "bold"},
            ),
            dcc.Dropdown(id="period", options=options, value="1y", clearable=False),
            dcc.RadioItems(
                id="metric",
                options=metric_options,
                value="base100",
                inline=True,
                style={"margin": "10px 0"},
            ),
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
    Input("metric", "value"),
)
def update_dashboard(period, metric="base100"):
    try:
        prices, report = load_data(period)
    except Exception as error:
        return go.Figure(), build_error_text(error), "", "", []

    return (
        build_figure(prices, metric),
        "",
        build_period_text(prices),
        build_context_text(report),
        build_kpi_table(prices),
    )


if __name__ == "__main__":
    app.run(debug=False)
