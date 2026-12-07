#!/usr/bin/env python3
"""Turn a deadlines CSV (date,title,source,notes) into an .ics calendar file.

  make_ics.py deadlines.csv deadlines.ics [--remind N]

All-day events, one per row, with a reminder N days before (default 3). Stdlib only; nothing is sent anywhere.
"""
import csv, datetime as dt, hashlib, sys


def esc(s):
    return (s or "").replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        sys.exit(2)
    src, out = argv[0], argv[1]
    remind = int(argv[argv.index("--remind") + 1]) if "--remind" in argv else 3
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//pl-gov-skills//pl-deadlines//EN", "CALSCALE:GREGORIAN"]
    n = 0
    with open(src, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if not (row.get("date") or "").strip():
                continue
            d = dt.date.fromisoformat(row["date"].strip())
            title = row.get("title", "").strip()
            uid = hashlib.sha1(f"{d}{title}".encode()).hexdigest() + "@pl-gov-skills"
            desc = f"Source: {row.get('source', '').strip()}\n{row.get('notes', '').strip()}".strip()
            lines += ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{now}",
                      f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d + dt.timedelta(days=1):%Y%m%d}",
                      f"SUMMARY:{esc(title)}", f"DESCRIPTION:{esc(desc)}",
                      "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(title)}", f"TRIGGER:-P{remind}D", "END:VALARM",
                      "END:VEVENT"]
            n += 1
    lines.append("END:VCALENDAR")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(lines) + "\r\n")
    print(f"{n} event(s) written to {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
