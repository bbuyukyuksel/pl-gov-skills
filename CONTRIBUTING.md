# Contributing

Thanks for helping keep these skills correct. Polish rules change often, and every fix helps someone.

## Ground rules
1. **Official sources only.** Every rule, deadline, address or amount needs an official URL (gov.pl, the authority's own site, ISAP/ELI, podatki.gov.pl, zus.pl, mos.cudzoziemcy.gov.pl…) and the date you checked it.
2. **No personal data, ever.** No real names, PESEL/NIP, document numbers, addresses, e-mails, phone numbers, employers, case dates, screenshots or files from a real case. Invent generic examples ("Example Sp. z o.o.", "ul. Przykładowa 1").
3. **Version and date.** For each skill you change, bump `metadata.version` (patch: wording/fix · minor: new rule/section · major: changed workflow), set `metadata.last-verified` to the day you checked and move `metadata.review-after` (6 months; tax skills: next 15 February), then run `python3 tools/validate_skills.py --fix-banners`. Add a line to `CHANGELOG.md`. CI rejects a changed skill without a version bump.
4. **New official document?** Add it to `sources/manifest.json` and run `python3 tools/check_sources.py --update`. Only official blank forms and brochures; any other binary (scan, screenshot, filled form) is blocked.
5. **Human authors only.** Commit messages carry no AI co-author trailers or tool signatures (`Co-Authored-By: Claude …`, `Co-authored-by: Copilot …`, "Generated with …", session links), whatever tool helped you. You are the author. The commit-msg and pre-push hooks and CI reject them (`tools/check_commit_trailers.py`).
6. **Changed the scanner?** Add synthetic cases to `tools/tests/test_scan.py` (build values at run time, never as literals) and run `python3 -m unittest discover -s tools/tests`.

## Workflow
```bash
gh repo fork bbuyukyuksel/pl-gov-skills --clone && cd pl-gov-skills
./install.sh --dev                       # enables the pre-commit / commit-msg / pre-push privacy hooks
git config user.email "<id>+<login>@users.noreply.github.com"   # keep your e-mail private
printf 'Your Name\nYour Street\n' > .pl-gov-private-terms         # optional local deny-list (git-ignored)
git switch -c update/<skill>-<topic>
# … edit …
python3 tools/validate_skills.py && python3 tools/scan_personal_data.py
git commit -am "<skill>: <what changed> (source, date)"
python3 tools/scan_personal_data.py --new-commits HEAD origin   # the pre-push hook runs this too
git push -u origin HEAD && gh pr create --repo bbuyukyuksel/pl-gov-skills
gh pr diff --repo bbuyukyuksel/pl-gov-skills | python3 tools/scan_personal_data.py --diff-stdin
```
AI agents follow the same steps (see `skills/pl-gov-basics/SKILL.md` §7) and must show you the diff and get your OK before committing, pushing or opening the PR.

CI (`privacy-and-validation`) re-runs the scanner and validator on every PR; a PR that fails it will not be merged.

If personal data got in anyway, follow [SECURITY.md](SECURITY.md).
