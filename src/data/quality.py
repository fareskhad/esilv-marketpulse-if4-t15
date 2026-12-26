# controle de qualite d'une serie avant les calculs
import math


def get_date(row):
    return row["date"]


# garde les lignes avec un prix de cloture valide, triees par date, sans date en double
def clean_rows(rows, name):
    cleaned = []
    seen_dates = set()
    for row in sorted(rows, key=get_date):
        close = row.get("close")
        if close is None or math.isnan(close) or close <= 0:
            continue
        if row["date"] in seen_dates:
            continue
        seen_dates.add(row["date"])
        cleaned.append(row)

    if len(cleaned) < 2:
        raise ValueError(f"La serie {name} a moins de 2 jours avec un prix valide")
    return cleaned
