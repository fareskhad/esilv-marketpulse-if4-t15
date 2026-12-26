# teste le chargement de l'echantillon hors ligne, sans internet
import json

from data.sample import SAMPLE_DIR, load_sample_info, load_sample_prices


def write_sample(folder):
    (folder / "prices.csv").write_text(
        "date,TTE,BNP,CAC40\n"
        "2026-12-01,50.0,70.0,8000.0\n"
        "2026-12-02,55.0,66.5,8400.0\n"
        "2026-12-03,60.0,63.0,8800.0\n"
    )
    info = {"source": "Yahoo Finance via yfinance", "extracted_on": "2026-12-26"}
    (folder / "info.json").write_text(json.dumps(info))


def test_load_sample_prices(tmp_path):
    write_sample(tmp_path)

    prices = load_sample_prices(tmp_path)

    assert list(prices) == ["TTE", "BNP", "CAC40"]
    assert prices["TTE"][0] == {"date": "2026-12-01", "close": 50.0}
    assert prices["CAC40"][-1] == {"date": "2026-12-03", "close": 8800.0}


def test_load_sample_info(tmp_path):
    write_sample(tmp_path)

    assert load_sample_info(tmp_path)["extracted_on"] == "2026-12-26"


def test_committed_sample_has_one_year():
    # l'echantillon du depot doit couvrir environ un an de bourse pour les trois series
    prices = load_sample_prices(SAMPLE_DIR)
    info = load_sample_info(SAMPLE_DIR)

    for ticker in ["TTE", "BNP", "CAC40"]:
        assert len(prices[ticker]) > 200
    assert info["source"] == "Yahoo Finance via yfinance"
