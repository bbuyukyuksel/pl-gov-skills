#!/usr/bin/env python3
"""NBP average rate (table A) from the last business day BEFORE a given date (art. 11a PIT act).

Usage:
  nbp_rate.py USD 2025-03-14                 -> one rate
  nbp_rate.py --csv in.csv out.csv           -> in.csv columns: date,currency[,amount]; adds rate_date,rate[,amount_pln]

Amounts are computed with Decimal and rounded half-up to the grosz (0.01 PLN); round the
section totals as the form requires. Network errors are retried; a row that cannot be converted
stops the run with its line number, so no half-converted file is written.
Only public NBP data is requested (currency code + date range); no personal data leaves the machine.
"""
import csv, datetime as dt, json, sys, time, urllib.error, urllib.request
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

API = "https://api.nbp.pl/api/exchangerates/rates/a/{cur}/{start}/{end}/?format=json"
_cache = {}


def fail(msg):
    print(f"nbp_rate: {msg}", file=sys.stderr)
    sys.exit(2)


def rate_before(currency, day):
    cur = (currency or "").strip().lower()
    if not cur.isalpha() or len(cur) != 3:
        raise ValueError(f"bad currency code '{currency}'")
    d = dt.date.fromisoformat((day or "").strip())
    if cur == "pln":
        return d.isoformat(), Decimal(1)
    if (cur, d) in _cache:
        return _cache[(cur, d)]
    end = d - dt.timedelta(days=1)            # strictly BEFORE the event day
    start = end - dt.timedelta(days=14)       # covers long holiday breaks
    url = API.format(cur=cur, start=start.isoformat(), end=end.isoformat())
    req = urllib.request.Request(url, headers={"User-Agent": "pl-gov-skills-nbp-rate/1.1", "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                rates = json.load(r)["rates"]
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise ValueError(f"NBP has no table A rate for {cur.upper()} between {start} and {end}")
            err = e
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as e:
            err = e
        time.sleep(2 * (attempt + 1))
    else:
        raise ConnectionError(f"NBP API not reachable for {cur.upper()} {day}: {err}")
    last = max(rates, key=lambda x: x["effectiveDate"])
    _cache[(cur, d)] = (last["effectiveDate"], Decimal(str(last["mid"])))
    return _cache[(cur, d)]


def main(argv):
    if len(argv) == 2 and not argv[0].startswith("-"):
        try:
            rd, r = rate_before(argv[0], argv[1])
        except (ValueError, ConnectionError) as e:
            fail(str(e))
        print(f"{argv[0].upper()} event {argv[1]} -> NBP table A {rd}: {r}")
        return
    if len(argv) == 3 and argv[0] == "--csv":
        with open(argv[1], newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = {"date", "currency"} - set(reader.fieldnames or [])
            if missing:
                fail(f"{argv[1]} needs columns date,currency[,amount]; missing: {', '.join(sorted(missing))}")
            rows = list(reader)
        if not rows:
            fail(f"{argv[1]} has no data rows")
        out = []
        for n, row in enumerate(rows, 2):
            try:
                rd, r = rate_before(row["currency"], row["date"])
                row["rate_date"], row["rate"] = rd, str(r)
                if (row.get("amount") or "").strip():
                    amount = Decimal(row["amount"].strip().replace(",", "."))
                    row["amount_pln"] = str((amount * r).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
            except (ValueError, InvalidOperation, ConnectionError) as e:
                fail(f"{argv[1]} line {n}: {e}")
            out.append(row)
        fields = list(dict.fromkeys(k for row in out for k in row))
        with open(argv[2], "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(out)
        print(f"{len(out)} rows -> {argv[2]}")
        return
    print(__doc__)
    sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
