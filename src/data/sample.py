# charge l'echantillon hors ligne enregistre dans data/sample par scripts/make_sample.py
import csv
import json
from pathlib import Path

from data.quality import clean_rows

SAMPLE_DIR = Path(__file__).resolve().parents[2] / "data" / "sample"
TICKERS = ["TTE", "BNP", "CAC40"]


# meme format que fetch_all_prices : une liste de lignes par serie
def load_sample_prices(sample_dir=SAMPLE_DIR):
    prices = {}
    for ticker in TICKERS:
        prices[ticker] = []

    with open(Path(sample_dir) / "prices.csv", newline="") as file:
        for line in csv.DictReader(file):
            for ticker in TICKERS:
                prices[ticker].append({"date": line["date"], "close": float(line[ticker])})

    for ticker in TICKERS:
        prices[ticker] = clean_rows(prices[ticker], ticker)
    return prices


# source et date d'extraction de l'echantillon
def load_sample_info(sample_dir=SAMPLE_DIR):
    with open(Path(sample_dir) / "info.json") as file:
        return json.load(file)
