#!/usr/bin/env python3
"""NBP average rate (table A) from the last business day BEFORE a given date (art. 11a PIT act).

Usage:
  nbp_rate.py USD 2025-03-14                 -> one rate
  nbp_rate.py --csv in.csv out.csv           -> in.csv columns: date,currency[,amount]; adds rate_date,rate[,amount_pln]

Only public NBP data is requested (currency code + date range); no personal data leaves the machine.
"""
import csv, datetime as dt, json, sys, urllib.request, urllib.error

API = "https://api.nbp.pl/api/exchangerates/rates/a/{cur}/{start}/{end}/?format=json"
_cache = {}

def rate_before(currency: str, day: str):
    cur = currency.strip().lower()
    if cur == "pln":
        return day, 1.0
    d = dt.date.fromisoformat(day)
    key = (cur, d)
    if key in _cache:
        return _cache[key]
    end = d - dt.timedelta(days=1)            # strictly BEFORE the event day
    start = end - dt.timedelta(days=14)       # covers long holiday breaks
    url = API.format(cur=cur, start=start.isoformat(), end=end.isoformat())
    req = urllib.request.Request(url, headers={"User-Agent": "nbp-rate-helper"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            rates = json.load(r)["rates"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"NBP has no table A rate for {currency} between {start} and {end} (HTTP {e.code})")
    last = max(rates, key=lambda x: x["effectiveDate"])
    _cache[key] = (last["effectiveDate"], float(last["mid"]))
    return _cache[key]

def main(argv):
    if len(argv) == 2:
        rd, r = rate_before(argv[0], argv[1])
        print(f"{argv[0].upper()} event {argv[1]} -> NBP table A {rd}: {r}")
        return
    if len(argv) == 3 and argv[0] == "--csv":
        with open(argv[1], newline="") as f:
            rows = list(csv.DictReader(f))
        out = []
        for row in rows:
            rd, r = rate_before(row["currency"], row["date"])
            row["rate_date"], row["rate"] = rd, r
            if row.get("amount"):
                row["amount_pln"] = round(float(row["amount"]) * r, 2)
            out.append(row)
        with open(argv[2], "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
            w.writeheader(); w.writerows(out)
        print(f"{len(out)} rows -> {argv[2]}")
        return
    print(__doc__); sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
