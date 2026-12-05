---
name: pl-check-ppk
description: Check a person's Polish PPK (Pracownicze Plany Kapitałowe, employee capital plan) accounts on their own through MojePPK (rachunek.mojeppk.pl, login via login.gov.pl) - which financial institution holds each account, which employer opened it, contributions by the employee / employer / state, current value, last contribution - and explain what happens to PPK after a job ends. Use on "check my PPK", "where is my PPK", "how much is in my PPK", "what happens to my PPK after I leave the job", "PPK account details".
---

# PPK check (MojePPK)

Read `pl-gov-basics` first.

## Why this skill exists

- After a job ends, people often ask the former employer's HR or payroll for "PPK account details". Usually there's no need.
- The state portal **MojePPK** (run by PFR, the state development fund) shows every PPK account of a person, at every institution, after a login.gov.pl login.
- The financial institution's own portal needs separate credentials, which the user may never have activated. MojePPK doesn't.

## Access

1. Open https://www.mojeppk.pl → **"Zaloguj się"**. It opens https://rachunek.mojeppk.pl/auth/login (verify the URL; fake "MojePPK" messages exist).
2. **The user** chooses "Zaloguj się przez login.gov.pl" and signs in with Profil Zaufany, e-dowód or mObywatel.
   - The agent never types passwords or codes.
   - No separate MojePPK registration is needed for this route.
3. The page language can be switched to English.

## What to read (read-only)

- **Dashboard / Pulpit:**
  - current value of all PPK accounts,
  - contributions split into the employee's own, the employer's and the state's (wpłata powitalna + dopłaty roczne),
  - date of the last contribution.
- **Lista rachunków / List of accounts:** one row per account, with:
  - the employer that signed the PPK agreement. Its legal name may differ from the employment contract's (e.g. a group company); note it, don't treat it as an error,
  - the financial institution (TFI / PTE / insurer),
  - contract date, total contributions, current value.
- **Generate report:** a PDF summary. It is a download, so ask the user first, then file it under `documents/1_source_documents/` (e.g. `PPK_report_<date>.pdf`).

## Analyse and explain

| Check | How |
|---|---|
| Last contribution vs. last salary | Contributions arrive with or after payroll, so the final month's contribution can show up weeks after the job ends. If it is still missing after the final payslip, ask payroll. |
| Several accounts | Each employer opens its own account. Old accounts can be merged (transfer to the newest), on request at the institution. |
| After a job ends | The account stays open and the money stays invested. No action is required. |
| New employer | The new employer opens a new PPK account, unless the user opts out with a written declaration. The user can ask to transfer the old balance into it. |
| Withdrawals | Possible at any time, but an early withdrawal loses the state money and part of the employer's contribution and is taxed. Point to official rules; don't advise. |
| Leaving Poland | The account can stay. Rules for withdrawal or transfer abroad change, so check mojeppk.pl before saying anything. |

Re-verify every rule above on mojeppk.pl (sections "Dla pracownika", FAQ) before telling the user; mark facts as "at the time of writing".

## Output

A short summary in the user's language:
- one table row per account: employer, institution, contract date, total contributions, current value,
- the split: own / employer / state,
- the last contribution date and whether it matches the last payslip,
- open points, e.g. a name mismatch, a missing final contribution, or a possible merge of old accounts.

Write it into the case log. Not financial advice: the agent explains the rules and the user decides what to do.
