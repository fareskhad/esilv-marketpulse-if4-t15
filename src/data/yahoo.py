# recupere les prix journaliers de Yahoo Finance pour les deux actions et le CAC 40
import yfinance as yf

from data.quality import clean_rows

# nom qu'on utilise dans le projet -> symbole chez Yahoo
YAHOO_SYMBOLS = {
    "TTE": "TTE.PA",
    "BNP": "BNP.PA",
    "CAC40": "^FCHI",
}


def fetch_prices(ticker, period="1y", interval="1d"):
    if ticker not in YAHOO_SYMBOLS:
        raise ValueError(f"Ticker inconnu : {ticker}")

    history = yf.Ticker(YAHOO_SYMBOLS[ticker]).history(
        period=period, interval=interval, auto_adjust=False
    )
    if history.empty:
        raise ValueError(f"Yahoo n'a renvoye aucune donnee pour {ticker}")

    # une ligne par jour, toujours avec les memes colonnes
    rows = []
    for date, row in history.iterrows():
        rows.append(
            {
                "date": date.strftime("%Y-%m-%d"),
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": float(row["Volume"]),
            }
        )
    # on retire les jours sans prix valide avant de renvoyer la serie
    return clean_rows(rows, ticker)


def fetch_all_prices(period="1y", interval="1d"):
    prices = {}
    for ticker in YAHOO_SYMBOLS:
        prices[ticker] = fetch_prices(ticker, period, interval)
    return prices


if __name__ == "__main__":
    for ticker, rows in fetch_all_prices().items():
        print(f"{ticker:6} {len(rows)} jours, du {rows[0]['date']} au {rows[-1]['date']}")
