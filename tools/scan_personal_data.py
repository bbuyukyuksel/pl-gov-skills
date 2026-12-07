#!/usr/bin/env python3
"""Block personal data from entering this public repo. Fails CLOSED: any git error exits 2.

Usage:
  scan_personal_data.py                    # every tracked file + its path (working tree)
  scan_personal_data.py --staged           # staged additions, new file names, new binaries (pre-commit)
  scan_personal_data.py --range A..B       # EVERY commit in A..B one by one: added lines, paths,
                                           #   binaries, commit message, author/committer e-mail
  scan_personal_data.py --range B          # every commit reachable from B (first push / new repo)
  scan_personal_data.py --new-commits SHA REMOTE   # commits in SHA not yet on REMOTE (pre-push)
  scan_personal_data.py --message FILE     # a commit message (commit-msg hook)
  scan_personal_data.py --text-stdin       # plain text, e.g. a PR title + body
  scan_personal_data.py --diff-stdin       # a unified diff, e.g. `gh pr diff 12 | ...`
  scan_personal_data.py FILE...            # given files

What it looks for (checksums used where they exist, to keep false alarms low):
  PESEL (also with a space after the date part; scan:ok), NIP (formatted, or next to the word NIP), IBAN (any country, any
  case, mod-97), Polish account numbers with spaces or dashes, payment-card numbers (Luhn),
  e-mail (also obfuscated with (at) / [dot]; scan:ok), phone numbers (+48 / 0048 / mobile / landline),
  e-Doręczenia addresses, ID-card / passport / residence-card numbers, land-register (KW) numbers,
  street addresses ("ul." + name + number; scan:ok), dates of birth, absolute home paths, and new binary files
  (scans, screenshots, filled forms) unless pinned in sources/manifest.json with a matching hash.
Private deny-list: one term per line in .pl-gov-private-terms (git-ignored) or $PL_GOV_PRIVATE_TERMS.
  Matching ignores case and Polish/Turkish/German diacritics (ł=l, ü=u, ş=s ...).
Public exceptions: tools/scan_allowlist.txt (each entry needs "# <official source URL>").
  A single line can be excused with the marker  scan:ok  (reviewers see it in the diff).
In CI ($CI set) found values are masked so they do not end up in public logs.
Exit: 0 clean, 1 findings, 2 usage or git error. Only stdlib; nothing is sent anywhere.
"""
import hashlib, json, os, re, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("PL_GOV_ROOT") or subprocess.run(
    ["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or os.path.dirname(HERE)
CI = bool(os.environ.get("CI"))
BINARY_EXT = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".zip", ".ico", ".webp", ".heic", ".tif", ".tiff",
              ".bmp", ".doc", ".docx", ".xls", ".xlsx", ".odt", ".ods", ".eml", ".msg", ".p7s", ".sig"}
PLACEHOLDER_USERS = {"<name>", "<user>", "$user", "${user}", "user", "you", "me", "example", "username", "name"}


def die(msg):
    print(f"scan_personal_data: {msg}", file=sys.stderr)
    sys.exit(2)


def git(*a, binary=False):
    r = subprocess.run(["git", *a], capture_output=True, cwd=ROOT)
    if r.returncode != 0:
        die(f"git {' '.join(a)} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout if binary else r.stdout.decode("utf-8", errors="replace")


def fold(s):
    s = s.lower().replace("ł", "l").replace("ı", "i").replace("ß", "ss")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def load_lines(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            return [l.rstrip("\n") for l in f if l.strip() and not l.lstrip().startswith("#")]
    except FileNotFoundError:
        return []


ALLOW_PATH = os.environ.get("PL_GOV_ALLOWLIST", os.path.join(ROOT, "tools", "scan_allowlist.txt"))
ALLOW = [a for a in (l.split("#", 1)[0].strip() for l in load_lines(ALLOW_PATH)) if a]
PRIVATE = [fold(t.strip()) for t in load_lines(os.environ.get("PL_GOV_PRIVATE_TERMS", os.path.join(ROOT, ".pl-gov-private-terms")))]
PRIVATE = [t for t in PRIVATE if len(t) >= 3]


# ---------- validators ----------
def digits(s):
    return re.sub(r"\D", "", s)


def pesel_ok(s):
    d = [int(c) for c in digits(s)]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    if (10 - sum(a * b for a, b in zip([1, 3, 7, 9, 1, 3, 7, 9, 1, 3], d)) % 10) % 10 != d[10]:
        return False
    mm, dd = int(digits(s)[2:4]) % 20, int(digits(s)[4:6])
    return 1 <= mm <= 12 and 1 <= dd <= 31


def nip_ok(s):
    d = [int(c) for c in digits(s)]
    if len(d) != 10 or len(set(d)) == 1:
        return False
    c = sum(a * b for a, b in zip([6, 5, 7, 2, 3, 4, 5, 6, 7], d)) % 11
    return c != 10 and c == d[9]


def iban_ok(s):
    s = re.sub(r"[\s-]", "", s).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", s):
        return False
    return int("".join(str(int(ch, 36)) for ch in s[4:] + s[:4])) % 97 == 1


def luhn_ok(s):
    d = [int(c) for c in digits(s)][::-1]
    if not 13 <= len(d) <= 19 or len(set(d)) == 1:
        return False
    return sum(x if i % 2 == 0 else (x * 2 - 9 if x * 2 > 9 else x * 2) for i, x in enumerate(d)) % 10 == 0


def pl_id_card_ok(s):
    s = re.sub(r"\s", "", s).upper()
    vals = [ord(c) - 55 for c in s[:3]] + [int(c) for c in s[3:]]
    return sum(a * b for a, b in zip(vals, [7, 3, 1, 0, 7, 3, 1, 7, 3])) % 10 == vals[3]


# Prefixes that look like document numbers but are form / standard names.
NOT_ID_PREFIX = {"PIT", "CIT", "VAT", "ZUS", "ZUA", "ZWU", "ZSW", "ZZA", "RCA", "RSA", "DRA", "ISO", "RFC", "UTF",
                 "NIP", "KRS", "ZAP", "ZFA", "IFT", "ORD", "SHA", "MD", "PSZ", "KRB", "PL", "EU", "UE", "AE", "SEC",
                 "CVE", "GHSA", "WN", "ZG", "IKE", "OKI", "PPK", "TFI", "DU", "MP", "V", "R"}
KEYWORD_ID = re.compile(r"dow[oó]d|paszport|passport|karta pobytu|karty pobytu|residence card|id card|document no|nr dok|seria", re.I)
KEYWORD_PHONE = re.compile(r"\btel\b|telefon|phone|mobile|kom[oó]rk|\bsms\b|whatsapp|\+48|0048", re.I)
KEYWORD_NIP = re.compile(r"\bNIP\b", re.I)
KEYWORD_DOB = re.compile(r"\bur\.|urodz|date of birth|\bDOB\b|born|data urodzenia|doğum", re.I)
MONEY = re.compile(r"zł|pln|eur|usd|€|\$|\bgr\b|kwot|amount", re.I)


def chk_id(hit, line):
    pre = re.match(r"[A-Za-z]+", hit).group(0).upper()
    if pre in NOT_ID_PREFIX:
        return False
    n = len(digits(hit))
    if len(pre) == 3 and n == 6:
        return pl_id_card_ok(hit) or bool(KEYWORD_ID.search(line))
    if len(pre) == 2 and n == 7:
        return hit[:2].isupper() or bool(KEYWORD_ID.search(line))
    return bool(KEYWORD_ID.search(line))  # 1 letter + 8 digits etc.: only next to a keyword


def chk_phone(hit, line):
    h = hit.strip()
    if h.startswith(("+48", "0048")) or KEYWORD_PHONE.search(line):
        return True
    if MONEY.search(line):
        return False
    d = digits(h)
    if len(d) == 9 and d[0] in "45678" and re.fullmatch(r"\d{3}[ -]?\d{3}[ -]?\d{3}", h):
        return True  # mobile ranges 45x, 5xx, 6xx, 7xx, 8xx
    return bool(re.fullmatch(r"\(?\d{2}\)?[ -]\d{3}[ -]\d{2}[ -]\d{2}", h))  # landline, 2-3-2-2 grouping


def chk_email(hit, line):
    local = hit.split("@")[0].lower()
    return local not in {"git", "noreply", "no-reply", "example", "user", "you", "name"} \
        and not re.search(r"@(example\.(com|org|pl)|users\.noreply\.github\.com)$", hit, re.I)


def chk_home(hit, line):
    user = re.split(r"[/\\]+", hit.rstrip("/\\"))[-1]
    return user.lower() not in PLACEHOLDER_USERS and not user.startswith(("<", "$", "{", "%"))


def chk_address(hit, line):
    return not re.search(r"przyk[lł]adow|example|xxx|<", hit, re.I)


CHECKS = [
    ("PESEL", re.compile(r"(?<![\d-])\d{6}[ -]?\d{5}(?![\d-])"), lambda h, l: pesel_ok(h)),
    ("NIP", re.compile(r"(?<![\d-])(?:\d{3}-?\d{3}-?\d{2}-?\d{2}|\d{3}-\d{2}-\d{2}-\d{3})(?![\d-])"),
     lambda h, l: nip_ok(h) and ("-" in h or bool(KEYWORD_NIP.search(l)))),
    ("IBAN", re.compile(r"\b[A-Za-z]{2}\d{2}(?:[ -]?[0-9A-Za-z]{4}){2,7}(?:[ -]?[0-9A-Za-z]{1,4})?\b"), lambda h, l: iban_ok(h)),
    ("PL account number", re.compile(r"(?<![\d-])\d{2}(?:[ -]?\d{4}){6}(?![\d-])"), lambda h, l: iban_ok("PL" + digits(h))),
    ("payment card", re.compile(r"(?<![\d-])(?:\d[ -]?){12,18}\d(?![\d-])"),
     lambda h, l: luhn_ok(h) and not iban_ok("PL" + digits(h)) and not pesel_ok(h)),
    ("e-mail", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), chk_email),
    ("e-mail (obfuscated)", re.compile(r"[A-Za-z0-9._%+-]+\s*[\[(]\s*(?:at|małpa)\s*[\])]\s*[A-Za-z0-9-]+(?:\s*[\[(]\s*dot\s*[\])]\s*|\.)[A-Za-z]{2,}", re.I),
     lambda h, l: True),
    ("phone", re.compile(r"(?<![\w+])(?:(?:\+|00)48[ -]?)?(?:\(?\d{2}\)?[ -]\d{3}[ -]\d{2}[ -]\d{2}|\d{3}[ -]?\d{3}[ -]?\d{3})(?![\d,.])"), chk_phone),
    ("e-Doręczenia address", re.compile(r"AE:PL-\d{5}-\d{5}-[A-Z]{5}-\d{2}", re.I), lambda h, l: True),
    ("ID / passport / residence card no.", re.compile(r"\b[A-Za-z]{1,3} ?\d{6,8}\b"), chk_id),
    ("land register (KW) no.", re.compile(r"\b[A-Z]{2}\d[A-Z]/\d{8}/\d\b"), lambda h, l: True),
    ("street address", re.compile(r"\b(?:ul|al|os|pl)\.\s?[A-ZŁŚŻŹĆÓ][\wĀ-ſ-]+(?:\s[A-ZŁŚŻŹĆÓ][\wĀ-ſ-]*){0,3}\s\d{1,4}[A-Za-z]?(?:\s?/\s?\d{1,4}[A-Za-z]?)?"), chk_address),
    ("date of birth", re.compile(r"\b(?:\d{1,2}[./-]\d{1,2}[./-](?:19|20)\d{2}|(?:19|20)\d{2}-\d{2}-\d{2})\b"), lambda h, l: bool(KEYWORD_DOB.search(l))),
    ("home path", re.compile(r"(?:/Users/|/home/|[A-Za-z]:\\\\?Users\\\\?)[^\s/\\'\"`)]+"), chk_home),  # scan:ok
]


def allowed(hit):
    return any(a in hit for a in ALLOW)


def scan_line(line, label, n):
    if "scan:ok" in line:
        return []
    found = []
    for name, rx, valid in CHECKS:
        for m in rx.finditer(line):
            hit = m.group(0)
            if valid(hit, line) and not allowed(hit):
                found.append((label, n, name, hit))
    low = fold(line)
    for a in ALLOW:  # e.g. a public GitHub handle that contains a private surname
        low = low.replace(fold(a), " ")
    for term in PRIVATE:
        if term in low:
            found.append((label, n, "private term", term))
    return found


def scan_text(text, label):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        out += scan_line(line, label, n)
    return out


def scan_path(path):
    return [("(file name) " + path, 0, name, hit) for (_, _, name, hit) in scan_line(path, path, 0)]


def manifest_pins():
    try:
        m = json.load(open(os.path.join(ROOT, "sources", "manifest.json"), encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}
    return {s["local_copy"]: s["sha256"] for s in m.get("sources", []) if s.get("local_copy") and s.get("sha256")}


def check_binary(path, data):
    if manifest_pins().get(path) == hashlib.sha256(data).hexdigest():
        return []
    return [(path, 0, "binary file", "not pinned in sources/manifest.json (scans, screenshots and filled "
             "forms may hold personal data; pin official documents with check_sources.py --update)")]


def is_binary(path, data=None):
    return os.path.splitext(path)[1].lower() in BINARY_EXT or (data is not None and b"\0" in data[:8000])


def parse_diff(diff):
    """{path: [(line_no, text)]} of added lines. Header lines are only read outside hunks, so an
    added line that itself starts with '++' is still scanned."""
    out, cur, ln, in_hunk = {}, None, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            cur, in_hunk = None, False
        elif not in_hunk and line.startswith("+++ "):
            p = line[4:]
            cur = p[2:] if p.startswith("b/") else (None if p == "/dev/null" else p)
            if cur is not None:
                out.setdefault(cur, [])
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            ln, in_hunk = (int(m.group(1)) - 1 if m else 0), True
        elif in_hunk and cur is not None:
            if line.startswith("+"):
                ln += 1
                out[cur].append((ln, line[1:]))
            elif line.startswith(" "):
                ln += 1
    return out


def scan_diff(diff):
    found = []
    for path, lines in parse_diff(diff).items():
        found += scan_path(path)
        if is_binary(path):
            continue
        for ln, text in lines:
            found += scan_line(text, path, ln)
    return found


def scan_commit(sha):
    tag, found = sha[:10], []
    for v in git("show", "-s", "--format=%ae%n%ce%n%an%n%cn", sha).splitlines():
        found += [(f"commit {tag} author/committer", 0, n, h) for (_, _, n, h) in scan_line(v, "", 0)]
    found += [(f"commit {tag} message", n, nm, h) for (_, n, nm, h) in scan_text(git("show", "-s", "--format=%B", sha), "")]
    diff = git("show", "--format=", "-U0", "--no-color", "--no-ext-diff", "--no-renames", sha)
    found += [(f"{p} @{tag}", n, nm, h) for (p, n, nm, h) in scan_diff(diff)]
    for line in git("show", "--format=", "--name-status", "--no-renames", "--diff-filter=AM", sha).splitlines():
        path = line.split("\t", 1)[1]
        if is_binary(path):
            found += [(f"{p} @{tag}", n, nm, h) for (p, n, nm, h) in check_binary(path, git("show", f"{sha}:{path}", binary=True))]
    return found


def mask(hit):
    return hit if not CI or len(hit) < 4 else hit[:2] + "*" * (len(hit) - 3) + hit[-1]


def scan_tree(files):
    found = []
    for f in files:
        p = f if os.path.isabs(f) else os.path.join(ROOT, f)
        rel = os.path.relpath(p, ROOT)
        found += scan_path(rel)
        if not os.path.isfile(p):
            continue
        data = open(p, "rb").read()
        if is_binary(rel, data):
            found += check_binary(rel, data)
            continue
        text = data.decode("utf-8", errors="replace")
        if os.path.abspath(p) == os.path.abspath(ALLOW_PATH):
            for n, line in enumerate(text.splitlines(), 1):
                if line.strip() and not line.lstrip().startswith("#") and not re.search(r"#\s*https?://", line):
                    found.append((rel, n, "allowlist entry without an official source URL", line.strip()))
            continue
        found += scan_text(text, rel)
    return found


def main(argv):
    if argv[:1] == ["--staged"]:
        found = scan_diff(git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff", "--no-renames"))
        for line in git("diff", "--cached", "--name-status", "--no-renames", "--diff-filter=AM").splitlines():
            path = line.split("\t", 1)[1]
            if is_binary(path):
                found += check_binary(path, git("show", f":{path}", binary=True))
            if os.path.abspath(os.path.join(ROOT, path)) == os.path.abspath(ALLOW_PATH):
                found += scan_tree([path])
    elif argv[:1] == ["--range"]:
        if len(argv) != 2 or not argv[1]:
            die("--range needs A..B or a single commit")
        found = [x for s in git("rev-list", "--reverse", argv[1]).split() for x in scan_commit(s)]
    elif argv[:1] == ["--new-commits"]:
        if len(argv) != 3:
            die("--new-commits needs SHA REMOTE")
        shas = git("rev-list", "--reverse", argv[1], "--not", f"--remotes={argv[2]}").split()
        found = [x for s in shas for x in scan_commit(s)]
    elif argv[:1] == ["--message"]:
        if len(argv) != 2:
            die("--message needs a file")
        text = "\n".join(l for l in open(argv[1], encoding="utf-8", errors="replace").read().splitlines() if not l.startswith("#"))
        found = scan_text(text, "commit message")
    elif argv[:1] == ["--text-stdin"]:
        found = scan_text(sys.stdin.read(), "text")
    elif argv[:1] == ["--diff-stdin"]:
        found = scan_diff(sys.stdin.read())
    elif argv[:1] and argv[0].startswith("-"):
        die(f"unknown option {argv[0]} (see --help)")
    else:
        found = scan_tree(argv or git("ls-files", "--cached", "--others", "--exclude-standard").splitlines())  # untracked too
    if found:
        print("Possible personal data found. Remove it (and from history if it was committed). For a PUBLIC value,")
        print("add it to tools/scan_allowlist.txt with its official source URL, or mark that line with scan:ok.")
        for f, n, name, hit in found:
            print(f"  {f}:{n}: {name}: {mask(hit)}")
        sys.exit(1)
    print(f"personal-data scan: clean ({'private terms: %d' % len(PRIVATE) if PRIVATE else 'no private deny-list set'})")


if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        sys.exit(0)
    sys.stdin.reconfigure(errors="replace")
    main(sys.argv[1:])
