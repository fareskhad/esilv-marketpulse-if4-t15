# decoupe une periode dans des series deja chargees, sans rappeler Yahoo
import calendar
from datetime import date

# nombre de mois de chaque periode de la liste deroulante
PERIOD_MONTHS = {"1mo": 1, "6mo": 6, "1y": 12}


# meme jour, n mois plus tot (le 31 mars moins un mois donne le 28 ou 29 fevrier)
def months_before(day, months):
    year = day.year
    month = day.month - months
    while month <= 0:
        month += 12
        year -= 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(day.day, last_day))


# garde, dans chaque serie, les jours depuis la date de debut de la periode
def slice_period(prices, period):
    if period not in PERIOD_MONTHS:
        raise ValueError(f"Periode inconnue : {period}")

    last_date = None
    for rows in prices.values():
        series_last = date.fromisoformat(rows[-1]["date"])
        if last_date is None or series_last > last_date:
            last_date = series_last
    start = months_before(last_date, PERIOD_MONTHS[period]).isoformat()

    sliced = {}
    for ticker, rows in prices.items():
        sliced[ticker] = []
        for row in rows:
            if row["date"] >= start:
                sliced[ticker].append(row)
    return sliced
