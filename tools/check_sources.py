#!/usr/bin/env python3
"""Watch the official sources in sources/manifest.json for changes that matter.

  check_sources.py            # check everything; print a report
  check_sources.py --update   # (maintainers, AFTER reviewing the changes) store the new state:
                              #   new hashes/headers, refreshed local copies, reviewed amendments, known links
  check_sources.py --ci       # like default, and write sources/CHANGES.md (changed and unreachable listed apart)
Exit: 0 all ok · 2 something changed · 3 nothing changed but some source unreachable (retried 3x).

Source kinds:
  file     a fixed official document (form, brochure). HEAD first (Last-Modified, Content-Length, ETag);
           downloads and hashes only when those differ. A non-PDF answer (block page, login) is reported as
           unreachable, never as "changed".
  eli-act  an act in the Sejm ELI API (api.sejm.gov.pl). The list of amending acts ("Akty zmieniające")
           is compared with sources/eli/<id>.txt, so every NEW amendment is reported with its title and
           date. A consolidated-text PDF never changes, so hashing it says nothing.
  listing  an official page that lists forms. The set of links matching "pattern" is compared with
           "known_links": a new form variant or tax year shows up as a new link.
  page     an official HTML page (gov.pl, zus.pl...) whose text changes for unrelated reasons. Each phrase
           in "must_contain" (the facts the skills rely on) must still be in the page text (whitespace and
           case ignored). A missing phrase is reported as "changed": re-read the page.
Only public URLs are requested; no personal data is ever sent.
"""
import datetime as dt, gzip, hashlib, json, os, re, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "sources", "manifest.json")
UA = {"User-Agent": "pl-gov-skills-source-check/1.0 (+https://github.com/bbuyukyuksel/pl-gov-skills)", "Accept-Encoding": "identity"}
ELI = "https://api.sejm.gov.pl/eli/acts/"


class Unreachable(Exception):
    pass


def request(url, method="GET"):
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read() if method == "GET" else b""
                if data[:2] == b"\x1f\x8b":  # some servers gzip even when asked not to
                    data = gzip.decompress(data)
                return r.headers, data
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
            if isinstance(e, urllib.error.HTTPError) and e.code in (400, 401, 403, 404, 410):
                break
            time.sleep(2 * (attempt + 1))
    raise Unreachable(str(last))


def check_file(s, update):
    try:
        h, _ = request(s["url"], "HEAD")
        lm, cl, et = h.get("Last-Modified"), h.get("Content-Length"), h.get("ETag")
        if lm and cl and lm == s.get("last_modified") and int(cl) == s.get("bytes") and et == s.get("etag"):
            return "ok", ""
    except Unreachable:
        pass  # some servers refuse HEAD; fall back to GET
    h, data = request(s["url"])
    if "pdf" not in (h.get("Content-Type") or "").lower() and not data.startswith(b"%PDF"):
        raise Unreachable(f"got {h.get('Content-Type')} instead of a PDF (block page or moved?)")
    sha = hashlib.sha256(data).hexdigest()
    if sha == s.get("sha256"):
        if update:
            s.update(last_modified=h.get("Last-Modified"), etag=h.get("ETag"), bytes=len(data))
        return "ok", ""
    if update:
        s.update(sha256=sha, bytes=len(data), last_modified=h.get("Last-Modified"), etag=h.get("ETag"),
                 retrieved=dt.date.today().isoformat())
        if s.get("local_copy"):
            with open(os.path.join(ROOT, s["local_copy"]), "wb") as f:
                f.write(data)
    return "changed", "the document at this URL was replaced"


def check_eli(s, update):
    _, body = request(ELI + s["eli"])
    d = json.loads(body)
    acts = d.get("references", {}).get("Akty zmieniające", [])
    ids = sorted({a["id"] for a in acts})
    path = os.path.join(ROOT, "sources", "eli", s["eli"].replace("/", "-") + ".txt")
    known = set(open(path).read().split()) if os.path.exists(path) else set()
    new = [a for a in acts if a["id"] not in known]
    if update:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write("\n".join(ids) + "\n")
        s["reviewed"] = dt.date.today().isoformat()
    if not new:
        return "ok", ""
    lines = []
    for a in sorted(new, key=lambda a: a.get("date") or "")[-15:]:
        try:
            _, b = request(ELI + a["id"])
            t = json.loads(b).get("title", "")
        except Unreachable:
            t = "(title unavailable)"
        lines.append(f"  - {a['id']} in force {a.get('date')}: {t[:160]}")
    return "changed", f"{len(new)} new amending act(s):\n" + "\n".join(lines)


def check_listing(s, update):
    _, body = request(s["url"])
    links = sorted(set(re.findall(s["pattern"], body.decode("utf-8", errors="replace"))))
    if not links:
        raise Unreachable("no matching links found (page layout changed or blocked)")
    new = [l for l in links if l not in set(s.get("known_links", []))]
    if update:
        s["known_links"] = links
    return ("changed", "new: " + ", ".join(new)) if new else ("ok", "")


def page_text(body):
    t = body.decode("utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    for a, b in (("&nbsp;", " "), ("&amp;", "&"), ("&quot;", '"'), ("&#39;", "'"), ("&oacute;", "ó"), ("&ndash;", "–")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).lower()


def check_page(s, update):
    _, body = request(s["url"])
    text = page_text(body)
    if len(text) < 500:
        raise Unreachable("page text too short (block page or moved?)")
    missing = [ph for ph in s.get("must_contain", []) if re.sub(r"\s+", " ", ph).lower() not in text]
    if update and not missing:
        s["reviewed"] = dt.date.today().isoformat()
    return ("changed", "no longer found: " + "; ".join(f'"{m}"' for m in missing)) if missing else ("ok", "")


def main(argv):
    update = "--update" in argv
    with open(MANIFEST, encoding="utf-8") as f:
        m = json.load(f)
    changed, unreachable, ok = [], [], []
    for s in m["sources"]:
        kind = s.get("kind", "file")
        try:
            status, note = {"file": check_file, "eli-act": check_eli, "listing": check_listing, "page": check_page}[kind](s, update)
        except Unreachable as e:
            unreachable.append(f"- `{s['id']}` {s.get('url') or ELI + s.get('eli', '')}: {e}")
            continue
        line = f"- `{s['id']}` ({s['title']}), used by: {', '.join(s.get('used_by', [])) or '-'}" + (f"\n  {note}" if note else "")
        (changed if status == "changed" else ok).append(line)
    if update:
        with open(MANIFEST, "w", encoding="utf-8") as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write("\n")
    report = []
    if changed:
        report += ["## Changed: re-verify the skills that use these", *changed, ""]
    if unreachable:
        report += ["## Unreachable (not necessarily changed; retried 3x)", *unreachable, ""]
    report += [f"ok: {len(ok)} source(s)"]
    print("\n".join(report))
    if "--ci" in argv and (changed or unreachable):
        with open(os.path.join(ROOT, "sources", "CHANGES.md"), "w", encoding="utf-8") as f:
            f.write(f"# Official source check {dt.date.today().isoformat()}\n\n" + "\n".join(report) + "\n")
    sys.exit(2 if changed else 3 if unreachable else 0)


if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        sys.exit(0)
    main(sys.argv[1:])
