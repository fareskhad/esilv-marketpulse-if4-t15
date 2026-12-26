# calculs pour comparer une action au CAC 40
# chaque serie est une liste de lignes {"date": ..., "close": ...}


def check_not_empty(rows, name):
    if len(rows) == 0:
        raise ValueError(f"La serie {name} est vide")


# garde seulement les dates presentes dans toutes les series
def align_series(series):
    common_dates = None
    for name, rows in series.items():
        check_not_empty(rows, name)
        dates = set()
        for row in rows:
            dates.add(row["date"])
        if common_dates is None:
            common_dates = dates
        else:
            common_dates = common_dates & dates

    if len(common_dates) == 0:
        raise ValueError("Les series n'ont aucune date en commun")

    aligned = {}
    for name, rows in series.items():
        aligned[name] = []
        for row in rows:
            if row["date"] in common_dates:
                aligned[name].append(row)
    return aligned


# pour chaque serie : jours recus, jours communs et dates retirees par l'alignement
def alignment_report(series):
    aligned = align_series(series)
    report = {}
    for name, rows in series.items():
        kept_dates = set()
        for row in aligned[name]:
            kept_dates.add(row["date"])
        removed = []
        for row in rows:
            if row["date"] not in kept_dates:
                removed.append(row["date"])
        report[name] = {"received": len(rows), "common": len(aligned[name]), "removed": removed}
    return report


# le premier jour vaut 100, les autres jours suivent le prix
def base_100(rows):
    check_not_empty(rows, "base 100")
    first_close = rows[0]["close"]
    values = []
    for row in rows:
        values.append({"date": row["date"], "value": row["close"] / first_close * 100})
    return values


# rendement entre le premier et le dernier jour, en %
def total_return(rows):
    check_not_empty(rows, "rendement")
    first_close = rows[0]["close"]
    last_close = rows[-1]["close"]
    return (last_close / first_close - 1) * 100


# ecart entre le rendement de l'action et celui de l'indice, en points
def spread(stock_rows, index_rows):
    return total_return(stock_rows) - total_return(index_rows)
