# indicateurs de risque calcules sur les prix de cloture
import math
import statistics

# nombre de seances de bourse dans une annee, pour annualiser la volatilite
TRADING_DAYS = 252


# rendement d'un jour sur l'autre : prix du jour / prix de la veille - 1
def daily_returns(rows):
    returns = []
    for i in range(1, len(rows)):
        returns.append(rows[i]["close"] / rows[i - 1]["close"] - 1)
    return returns


# ecart-type des rendements journaliers, ramene a une annee, en %
def annual_volatility(rows):
    returns = daily_returns(rows)
    if len(returns) < 2:
        raise ValueError("Il faut au moins 3 jours pour calculer une volatilite")
    return statistics.stdev(returns) * math.sqrt(TRADING_DAYS) * 100


# plus forte baisse depuis un plus haut, en % (0 si le prix n'a jamais baisse)
def max_drawdown(rows):
    if len(rows) == 0:
        raise ValueError("La serie est vide")
    peak = rows[0]["close"]
    worst = 0.0
    for row in rows:
        if row["close"] > peak:
            peak = row["close"]
        drawdown = (row["close"] / peak - 1) * 100
        if drawdown < worst:
            worst = drawdown
    return worst


def drawdown_series(rows):
    if len(rows) == 0:
        raise ValueError("La serie est vide")

    peak = rows[0]["close"]
    values = []

    for row in rows:
        if row["close"] > peak:
            peak = row["close"]

        drawdown = (row["close"] / peak - 1) * 100
        values.append({"date": row["date"], "value": drawdown})

    return values


# correlation des rendements journaliers de deux series alignees, entre -1 et 1
def correlation(stock_rows, index_rows):
    stock_returns = daily_returns(stock_rows)
    index_returns = daily_returns(index_rows)
    if len(stock_returns) < 2:
        raise ValueError("Il faut au moins 3 jours pour calculer une correlation")
    return statistics.correlation(stock_returns, index_returns)
