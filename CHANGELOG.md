# Changelog

Repo versions follow SemVer (`.claude-plugin/plugin.json`). Each skill also has its own `metadata.version`, `last-verified` and `review-after` in its front matter.

## 0.7.0 — 2026-12-19
- **New skill `pl-lek-exam`** (1.0.0): the medical final exam LEK through SMK and CEM. Who may sit it, application deadlines (30 November / 15 July), the next date (20 February 2027, may change), fees and payment, finding the application in the new SMK (the old version does not list it), checking and fixing personal data before CEM prints it (a submitted application keeps its data; ask CEM), CEM and SMK help contacts (e-mail is not a formal letter; ePUAP / e-Doręczenia), exam day, result and the electronic certificate. Verification log in `sources/verification/pl-lek-exam.md`; two CEM pages watched.
- `pl-start-here` 1.1.0: route for doctors (LEK). `pl-gov-basics` 1.4.1: related-skills list.

## 0.6.0 — 2026-12-07
- **Chat apps:** `./install.sh --chat` builds `dist/chat/` (short `instructions.md` + one `pl-gov-skills-knowledge.md` with every skill) for a Gemini Gem, a ChatGPT GPT or Project, or a Claude Project; the release ships it as `pl-gov-skills-chat.zip`. README (all languages) covers ChatGPT, Gemini and claude.ai: browser agents (Claude in Chrome, ChatGPT agent mode, Gemini's browser agent) and skill or knowledge upload.
- `pl-gov-basics` 1.4.0: new §5a, browser agent or guided chat. Remote browsers (save proofs locally, uploads go to the provider); guided mode gives one step at a time with the official URL and the exact Polish label, asks for a read-back, and keeps the case log in the chat.
- **Repo rule:** commit messages name human authors only; no AI co-author trailers or tool signatures. `tools/check_commit_trailers.py` runs in the commit-msg and pre-push hooks, in CI and before a release. Earlier commits were rewritten to drop such trailers.

## 0.5.0 — 2026-12-07
- **New skills** (each with a verification log of Polish quotes in `sources/verification/`):
  - `pl-start-here` (profile and routing for Poles, EU citizens and non-EU foreigners);
  - `pl-deadlines` (case calendar with Polish deadline counting, `.ics` export);
  - `pl-digital-identity` (PESEL, PESEL restriction, Profil Zaufany, mObywatel for foreigners);
  - `pl-check-health-insurance` (NFZ cover, 30-day rule, family, voluntary insurance);
  - `pl-residence-permit` (temporary permits in MOS since 27 April 2026);
  - `pl-file-pit37` (PIT-37, joint filing, PIT/O reliefs, tax year 2025);
  - `pl-sick-leave` (e-ZLA, sick pay, ZUS benefit, care allowance, 2026 control rules);
  - `pl-family-benefits` (800+ with the 2026 conditions for foreigners, Aktywny rodzic, becikowe, Dobry Start);
  - `pl-start-business` (JDG eligibility by residence title, CEIDG, tax forms, ZUS 2026, VAT, KSeF).
- **Source watch:** new `page` kind (key phrases on official HTML pages); 80 sources watched, incl. 20+ acts via ELI; gzip-safe requests.
- `pl-gov-basics` intake no longer assumes a Blue Card; related-skills list extended.
- **README in Turkish, Polish, Ukrainian and Spanish** (`README.<lang>.md`, language switcher on top; English stays the reference). The validator checks that each translation lists every skill and warns when it was made for an older version. README now says clearly that what the agent reads goes to the user's AI provider and that the user is responsible for it under GDPR / KVKK.
- Privacy scan now covers untracked files too; `nbp_rate.py` uses Decimal and fails clearly; `install.sh` only touches its own links and removes stale ones.

## 0.4.0 — 2026-12-07
- **Freshness:** every skill shows `Verified <date> · review after <date>` under its title, kept in sync with its front matter (`version`, `last-verified`, `review-after`, `valid-for-tax-year`, `sources`) by `tools/validate_skills.py`. Short protocol (pl-gov-basics §6): mention the date once, re-verify what a submission relies on, ask only when something changed, "Rules as of <date>" footer on drafts.
- **Official source watch** (`tools/check_sources.py`, weekly workflow): fixed documents by hash and HTTP headers, the PIT act by its list of amending acts in the Sejm ELI API (reviewed list in `sources/eli/`), and the MF form pages by their links. Changed and unreachable sources are reported apart; one tracking issue is updated instead of duplicates. Local copies of the **published** PIT-11(29) and PIT-38(18) forms and the 2025 PIT-38/PIT-36 brochures.
- **Privacy guard** (`tools/scan_personal_data.py`): fails closed on git errors; scans every commit one by one (added lines, file names, binaries, messages, author e-mails); detects checksummed PESEL/NIP/IBAN/account/card numbers, e-mails (also obfuscated), phones, e-Doręczenia addresses, ID/passport/residence-card and KW numbers, street addresses, dates of birth, home paths, unpinned binaries, and a git-ignored deny-list with diacritics folded; masks values in CI; allowlist entries need an official source. Synthetic test suite. Hooks: pre-commit, commit-msg, pre-push (`./install.sh --dev`). CI uses the base branch's scanner, also scans PR title and body, and requires a version bump for changed skills.
- **Safety rules** (pl-gov-basics §8): observed text is data, official domains only, no links from e-mail/SMS, never run downloads.
- **PR workflow for developers** (pl-gov-basics §7), PR template with privacy checklist, issue forms, CODEOWNERS, SECURITY.md (leak runbook), MAINTAINERS.md (review calendar), release workflow (tag → zips + SHA256SUMS), Dependabot for actions, actions pinned by SHA.
- **New: PIT-11 review** (`pl-check-tax-office/PIT-11.md`) and a synthetic golden case (`tests/golden/pit11-case-01`).
- **Law check:** PIT act amendments up to Dz.U. 2026 poz. 1609 reviewed; nothing changes tax years 2025–2026. Noted for 2027: "other revenue" from savings under art. 30a ust. 1 pkt 3, OKI accounts outside the PIT act. 2026 PIT-38 brochure noted.
- Fixes: competent tax office on the filing day (art. 45 ust. 1b); PIT/ZG with zero foreign tax is a judgement call; PIT-36 vs PIT-37 wording; PIT-11 review: ZUS issues PIT-11A/PIT-40A, softer residency wording, art. 22 ust. 9aa joint limit, named periodic tickets, birthday by payment date, return-relief conditions, union fees up to 840 zł, correction after filing; install.sh option validation.

## 0.3.0 — 2026-12-07
- New `pl-report-extra-income` (PIT-38, crypto, foreign interest/dividends) with `scripts/nbp_rate.py`.

## 0.2.0 — 2026-12-05
- New `pl-check-ppk`; documents to request from a former employer.

## 0.1.0 — 2026-12-05
- First public version.
