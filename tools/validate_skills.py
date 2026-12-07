#!/usr/bin/env python3
"""Validate the skills and the repo's version / freshness bookkeeping.

  validate_skills.py                 # working tree
  validate_skills.py --index         # what is staged (pre-commit hook)
  validate_skills.py --base REF      # also: every skill changed since REF bumped its version (CI on PRs)
  validate_skills.py --fix-banners   # rewrite each skill's freshness line from its front matter

Per skill (skills/<name>/SKILL.md), errors on:
  front matter missing / unparsable; name != folder or not [a-z0-9-]; description missing or > 1024
  chars; metadata.version not SemVer; metadata.last-verified / review-after not real YYYY-MM-DD dates;
  review-after before last-verified; last-verified in the future (Europe/Warsaw); metadata.valid-for-
  tax-year not YYYY; a metadata.sources id missing from sources/manifest.json; the freshness line in
  the body not matching the front matter; a relative Markdown link that does not resolve.
Repo-wide errors: plugin.json / gemini-extension.json / top CHANGELOG entry versions differ; a manifest
  local_copy missing or not matching its sha256; manifest used_by disagreeing with the skills' sources;
  a translated README (README.<lang>.md) missing a skill, its "<!-- translation-of: X.Y.Z -->" marker,
  or a link to README.md; README.md not linking to every translation.
Warnings (exit 0): review-after has passed, so the skill is due for re-verification; a translated README
  made for an older repo version (still fine to ship, but worth updating).
Only stdlib. Exit 1 on errors, 2 on usage / git errors.
"""
import datetime as dt, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BANNER_RX = re.compile(r"^> \*\*Verified (\S+)\*\* · review after (\S+) · .*$", re.M)
BANNER = ("> **Verified {lv}** · review after {ra} · laws and portals change: run the freshness check in "
          "`pl-gov-basics` §6 before relying on this. Answer in the user's language.")
INDEX = "--index" in sys.argv


def git(*a):
    r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True)
    if r.returncode != 0:
        print(f"validate_skills: git {' '.join(a)} failed: {r.stderr.decode(errors='replace').strip()}", file=sys.stderr)
        sys.exit(2)
    return r.stdout.decode("utf-8", errors="replace")


def read_bytes(rel, ref=None):
    if ref is not None or INDEX:
        r = subprocess.run(["git", "show", f"{ref or ''}:{rel}"], cwd=ROOT, capture_output=True)
        return r.stdout if r.returncode == 0 else None
    p = os.path.join(ROOT, rel)
    return open(p, "rb").read() if os.path.isfile(p) else None


def read(rel, ref=None):
    b = read_bytes(rel, ref)
    return None if b is None else b.decode("utf-8-sig", errors="replace").replace("\r\n", "\n")


def scalar(v):
    v = v.strip()
    if v[:1] in "\"'":
        end = v.find(v[0], 1)
        return v[1:end] if end > 0 else v[1:]
    return re.sub(r"\s+#.*$", "", v).strip()


def front_matter(text):
    """YAML subset used by skills: scalars, quoted strings, inline comments, folded / literal blocks,
    nested maps and lists (block or [inline])."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    lines, data, i = text[4:end].split("\n"), {}, 0
    stack = [(-1, data)]
    while i < len(lines):
        raw = lines[i]
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        ind = len(raw) - len(raw.lstrip())
        while len(stack) > 1 and ind <= stack[-1][0]:
            stack.pop()
        cur, s = stack[-1][1], raw.strip()
        k, sep, v = s.partition(":")
        if not sep or s.startswith("- "):
            return None
        k, v = k.strip(), v.strip()
        if v in (">", "|", ">-", "|-", ">+", "|+"):
            block, i = [], i + 1
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > ind):
                block.append(lines[i].strip())
                i += 1
            cur[k] = (" " if v[0] == ">" else "\n").join(block).strip()
            continue
        if v == "":
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].strip().startswith("- "):
                items, i = [], j
                while i < len(lines) and lines[i].strip().startswith("- "):
                    items.append(scalar(lines[i].strip()[2:]))
                    i += 1
                cur[k] = items
                continue
            cur[k] = {}
            stack.append((ind, cur[k]))
            i += 1
            continue
        cur[k] = [scalar(x) for x in v[1:-1].split(",") if x.strip()] if v.startswith("[") and v.endswith("]") else scalar(v)
        i += 1
    return data


def date(v):
    try:
        return dt.date.fromisoformat(v) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(v or "")) else None
    except ValueError:
        return None


def today_pl():
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("Europe/Warsaw")).date()
    except Exception:
        return dt.datetime.now(dt.timezone.utc).date() + dt.timedelta(days=1)  # lenient without tz data


def skill_names():
    if INDEX:
        return sorted({p.split("/")[1] for p in git("ls-files", "skills").splitlines() if p.count("/") == 2 and p.endswith("/SKILL.md")})
    return sorted(n for n in os.listdir(os.path.join(ROOT, "skills")) if os.path.isfile(os.path.join(ROOT, "skills", n, "SKILL.md")))


def skill_md_files(name):
    if INDEX:
        return [p for p in git("ls-files", f"skills/{name}").splitlines() if p.endswith(".md")]
    d = os.path.join(ROOT, "skills", name)
    return [os.path.relpath(os.path.join(r, f), ROOT) for r, _, fs in os.walk(d) for f in fs if f.endswith(".md")]


def sources_of(md):
    s = md.get("sources", [])
    return [x.strip() for x in (s if isinstance(s, list) else str(s).split(",")) if x.strip()]


def check_links(rel, text, errors):
    base = os.path.dirname(rel)
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        target = m.group(1).split("#")[0]
        if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("/"):
            continue
        path = os.path.normpath(os.path.join(base, target))
        if read_bytes(path) is None and not os.path.isdir(os.path.join(ROOT, path)):
            errors.append(f"{rel}: link to '{target}' does not resolve")


def main(argv):
    fix = "--fix-banners" in argv
    base = None
    if "--base" in argv:
        i = argv.index("--base")
        if i + 1 >= len(argv):
            print("--base needs a git ref", file=sys.stderr)
            sys.exit(2)
        base = argv[i + 1]
    mt = read("sources/manifest.json")
    manifest = {s["id"]: s for s in json.loads(mt)["sources"]} if mt else {}
    today = today_pl()
    errors, warnings, used = [], [], {}
    for name in skill_names():
        rel = f"skills/{name}/SKILL.md"
        text = read(rel) or ""
        fm = front_matter(text)
        if fm is None:
            errors.append(f"{rel}: no parsable YAML front matter")
            continue
        if fm.get("name") != name or not NAME.match(name):
            errors.append(f"{rel}: name '{fm.get('name')}' must equal the folder and match [a-z0-9-]")
        desc = fm.get("description", "")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            errors.append(f"{rel}: description missing or longer than 1024 characters")
        md = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        v, lv, ra = str(md.get("version", "")), str(md.get("last-verified", "")), str(md.get("review-after", ""))
        if not SEMVER.match(v):
            errors.append(f"{rel}: metadata.version must be SemVer (got '{v}')")
        lvd, rad = date(lv), date(ra)
        if not lvd or not rad:
            errors.append(f"{rel}: metadata.last-verified / review-after must be real YYYY-MM-DD dates")
            continue
        if rad < lvd:
            errors.append(f"{rel}: review-after {ra} is before last-verified {lv}")
        if lvd > today:
            errors.append(f"{rel}: last-verified {lv} is in the future")
        if rad < today:
            warnings.append(f"{rel}: review-after {ra} has passed - re-verify against official sources")
        ty = md.get("valid-for-tax-year")
        if ty is not None and not re.fullmatch(r"\d{4}", str(ty)):
            errors.append(f"{rel}: metadata.valid-for-tax-year must be YYYY")
        for sid in sources_of(md):
            used.setdefault(sid, set()).add(name)
            if sid not in manifest:
                errors.append(f"{rel}: source id '{sid}' not in sources/manifest.json")
        want = BANNER.format(lv=lv, ra=ra)
        m = BANNER_RX.search(text)
        if fix and not INDEX:
            if m:
                text = text[:m.start()] + want + text[m.end():]
            else:
                h1 = re.search(r"^# .*$", text, re.M)
                text = text[:h1.end()] + "\n\n" + want + text[h1.end():] if h1 else text
            with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
                f.write(text)
        elif not m or m.group(1) != lv or m.group(2) != ra:
            errors.append(f"{rel}: freshness line missing or not matching the front matter (run --fix-banners)")
        for extra in skill_md_files(name):
            check_links(extra, read(extra) or "", errors)
        if base and git("diff", "--name-only", f"{base}...HEAD", "--", f"skills/{name}").split():
            old = front_matter(read(rel, ref=base) or "")
            omd = old.get("metadata", {}) if old and isinstance(old.get("metadata"), dict) else {}
            if omd and str(omd.get("version")) == v:
                errors.append(f"{rel}: changed since {base} but metadata.version was not bumped")
            if omd and str(omd.get("last-verified")) == lv:
                warnings.append(f"{rel}: changed since {base} but last-verified unchanged (fine for typo fixes only)")
        print(f"  {name:28} v{v:8} verified {lv}  review-after {ra}" + (f"  tax-year {ty}" if ty else ""))
    vers = {}
    for f in (".claude-plugin/plugin.json", "gemini-extension.json"):
        t = read(f)
        if t:
            vers[f] = json.loads(t).get("version")
    m = re.search(r"^## (\d+\.\d+\.\d+)", read("CHANGELOG.md") or "", re.M)
    if m:
        vers["CHANGELOG.md"] = m.group(1)
    if len(set(vers.values())) > 1:
        errors.append(f"version mismatch: {vers}")
    for sid, s in manifest.items():
        if s.get("local_copy"):
            data = read_bytes(s["local_copy"])
            if data is None:
                errors.append(f"manifest {sid}: local_copy {s['local_copy']} missing")
            elif hashlib.sha256(data).hexdigest() != s.get("sha256"):
                errors.append(f"manifest {sid}: local_copy does not match its sha256 (run check_sources.py --update)")
        if set(s.get("used_by", [])) != used.get(sid, set()):
            errors.append(f"manifest {sid}: used_by {sorted(s.get('used_by', []))} but cited by {sorted(used.get(sid, set()))}")
    names, repo_v = skill_names(), vers.get(".claude-plugin/plugin.json")
    files = git("ls-files").splitlines() if INDEX else os.listdir(ROOT)
    translations = sorted(f for f in files if re.fullmatch(r"README\.[a-z]{2}(?:-[A-Z]{2})?\.md", f))
    main_readme = read("README.md") or ""
    for f in translations:
        t = read(f) or ""
        missing = [n for n in names if f"skills/{n}/SKILL.md" not in t]
        if missing:
            errors.append(f"{f}: skills missing from the translation: {', '.join(missing)}")
        m = re.search(r"<!-- translation-of: (\d+\.\d+\.\d+) -->", t)
        if not m:
            errors.append(f"{f}: no '<!-- translation-of: X.Y.Z -->' marker")
        elif repo_v and m.group(1) != repo_v:
            warnings.append(f"{f}: translated for {m.group(1)}, repo is {repo_v}; compare with README.md")
        if "(README.md)" not in t:
            errors.append(f"{f}: no link back to README.md")
        if f"({f})" not in main_readme:
            errors.append(f"README.md: language switcher does not link to {f}")
    for f in sorted(set(re.findall(r"\((README\.[a-z]{2}(?:-[A-Z]{2})?\.md)\)", main_readme))):
        if f not in translations:
            errors.append(f"README.md: language switcher links to {f}, which does not exist")
    for w in warnings:
        print("WARN", w)
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        sys.exit(0)
    main(sys.argv[1:])
