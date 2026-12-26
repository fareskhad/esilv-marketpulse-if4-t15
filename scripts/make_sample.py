# enregistre un an de prix Yahoo dans data/sample, pour le mode hors ligne
import csv
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from analytics.comparison import align_series  # noqa: E402
from data.sample import SAMPLE_DIR, TICKERS  # noqa: E402
from data.yahoo import fetch_all_prices  # noqa: E402


def main():
    prices = align_series(fetch_all_prices(period="1y"))
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    # une ligne par jour, une colonne par serie
    with open(SAMPLE_DIR / "prices.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date"] + TICKERS)
        for i in range(len(prices["CAC40"])):
            line = [prices["CAC40"][i]["date"]]
            for ticker in TICKERS:
                line.append(round(prices[ticker][i]["close"], 4))
            writer.writerow(line)

    info = {
        "source": "Yahoo Finance via yfinance",
        "extracted_on": date.today().isoformat(),
        "period": "1y",
        "price": "cloture non ajustee",
    }
    with open(SAMPLE_DIR / "info.json", "w") as file:
        json.dump(info, file, indent=2)
        file.write("\n")

    print(f"{len(prices['CAC40'])} jours enregistres dans {SAMPLE_DIR}")


if __name__ == "__main__":
    main()
