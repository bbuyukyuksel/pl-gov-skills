# Security and privacy incidents

This repo must never contain personal data. If some got in anyway:

## Report it privately
Use [GitHub private vulnerability reporting](https://github.com/bbuyukyuksel/pl-gov-skills/security/advisories/new). Don't open a public issue and don't quote the value.

## Maintainer runbook
1. **Contain:** close the PR or revert on `main` right away. Treat the value as public from now on. Forks and clones may already have it.
2. **Rewrite history:** `git filter-repo --replace-text <file-with-the-values>` (or `--path <file> --invert-paths`) on a fresh clone, check with `python3 tools/scan_personal_data.py --range HEAD`, then force-push every affected branch and tag.
3. **Purge caches:** ask GitHub Support to remove cached views and pull-request refs ("Removing sensitive data from a repository" in GitHub Docs). Delete affected workflow runs and logs (the scanner masks values in CI, but check anyway).
4. **Tell the person concerned** what leaked, for how long and what was done. If an identity or bank number leaked, point them to restricting their PESEL in mObywatel and to their bank.
5. **Prevent it next time:** add a detector or test case (`tools/tests/test_scan.py`, synthetic values only) and note the fix in `CHANGELOG.md` without the value.

## Scope of the automatic guard
`tools/scan_personal_data.py` runs in the pre-commit, commit-msg and pre-push hooks (`./install.sh --dev`) and in CI on every PR and push, using the base branch's copy of the scanner. It is a safety net, not a guarantee: reviewers still read every diff.
