# Maintainers and review calendar

| Area | Maintainer | Second reviewer |
|---|---|---|
| All skills, tools, releases | @bbuyukyuksel | wanted, especially for tax (a Polish doradca podatkowy) and ZUS |

Tax changes (PIT-11, PIT-38, rates, limits) need a second reviewer once one is available.

## Recurring review calendar
| When | What | Skills |
|---|---|---|
| January | MF publishes the year's forms and brochures; new PIT-11 / PIT-38 variants; new limits | pl-check-tax-office, pl-report-extra-income |
| By 15 February | Twój e-PIT opens: re-verify field numbers, deadlines, reliefs; set `valid-for-tax-year` | same |
| March and September | ZUS rates, the annual contribution cap (30×), sick-pay rules | pl-check-zus, pl-check-ppk |
| Every 6 months | everything past `review-after` (`python3 tools/validate_skills.py` warns) | all |
| Weekly (automatic) | `official-sources-watch` opens or updates an issue | all |

GitHub pauses scheduled workflows in public repos after 60 days without activity. If the weekly watch stops, re-enable it under Actions → official-sources-watch → Enable workflow.

## Releasing
1. Bump `.claude-plugin/plugin.json`, `gemini-extension.json` and add the `CHANGELOG.md` entry (the validator checks they match).
2. `git tag -s vX.Y.Z && git push origin vX.Y.Z`. The `release` workflow runs all checks and publishes the zips with `SHA256SUMS`.

Recommended repo settings: protect `main`, require the `privacy-and-validation` check and CODEOWNERS review, enable private vulnerability reporting.
