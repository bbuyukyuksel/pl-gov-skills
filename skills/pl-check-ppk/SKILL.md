---
name: pl-check-ppk
description: Polish PPK (Pracownicze Plany Kapitałowe, employee capital plan) for foreigners. Check all PPK accounts yourself on MojePPK (rachunek.mojeppk.pl, login.gov.pl) - institution, employer, own / employer / state contributions, value, last contribution; get first access to the financial institution's own portal; what happens to PPK after a job ends and at a new employer (enrolment, opt-out declaration, re-enrolment, transfer); tax and ZUS effects (PIT-11, early withdrawal deductions); options when leaving Poland. Use on "check my PPK", "where is my PPK", "how much is in my PPK", "PPK login", "PPK at my new job", "opt out of PPK", "withdraw PPK", "PPK if I leave Poland".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-05"
  review-after: "2027-03-01"
---

# PPK check (MojePPK)

> **Verified 2026-12-05** · review after 2027-03-01 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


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
| Several accounts | Each employer opens its own account. A transfer to another PPK account (wypłata transferowa) is possible on instruction (see C). |
| After a job ends | The money stays on the account and stays invested ("pozostają na rachunku PPK"). No action is required. |

Mark every rule in this skill as "at the time of writing" and re-check it on mojeppk.pl → Strefa wiedzy, or in the PPK act (ustawa z 4.10.2018 o PPK, consolidated text on eli.gov.pl / isap.sejm.gov.pl), before telling the user. Where this file says **(verify)**, the rule was not confirmed on an official page when it was written.

## B. Access to the financial institution's own portal

MojePPK only shows the totals. Transactions, fund choice, the beneficiary (osoba uprawniona) and withdrawal or transfer instructions are handled in the **institution's** portal.

1. Find the institution on MojePPK → List of accounts.
2. Did the user ever receive a welcome package (pakiet powitalny) with login instructions, by post or e-mail, after enrolment? If yes, use it. The employer's enrolment letter may also contain them.
3. If nothing arrived or it was lost: the user contacts the **institution itself**, not the former employer, and asks for access. Official contacts: https://www.mojeppk.pl/lista-instytucji-finansowych.html
4. The user does the activation (identity check, passwords, SMS codes). The agent only finds the right contact and drafts the message.
5. Worth doing once access works:
   - check the account statement against the last payslip,
   - check or set the beneficiary (osoba uprawniona). Savings are private property and are inherited; a spouse is entitled to half on divorce or death in a transfer,
   - update the e-mail and postal address. Without access to the old work e-mail, the user would miss letters.

## C. New job and PPK

| Situation | What happens (verify the details) |
|---|---|
| Age 18–54 | The new employer enrols automatically, at the latest after about 90 days (3 months) of employment. Employment in the previous 12 months counts. |
| Age 55–70 | Only on the employee's request (wniosek o zawarcie umowy o prowadzenie PPK). Not possible after 70. |
| Don't want PPK | Written **deklaracja o rezygnacji** to the employer. It can be withdrawn later with a "wniosek o dokonywanie wpłat". |
| Re-enrolment | Every 4 years the employer re-enrols those who opted out (2023, then **2027**). To stay out, the user submits a new declaration. |
| Old account | It stays where it is. The user can move the money into the new PPK account with a transfer instruction (wypłata transferowa, executed within about 14 days). Whether a transfer is automatic, and the user's duty to tell the new employer about old accounts, are set in the act (**verify** art. 19 and art. 102 before advising). |

## D. Tax and ZUS

- **Employer contribution:** for the employee it is taxable income from employment. It is taxed through payroll and appears on the **PIT-11**, so a higher salary isn't the only reason the tax is higher (**verify** on podatki.gov.pl).
- **ZUS:** the employer's PPK contribution isn't part of the basis for pension and disability (emerytalne / rentowe) contributions (art. 26 ust. 5, **verify** the wording).
- **Early withdrawal (zwrot) before 60:** the user gets the balance minus:
  - **30% of the employer-financed part**, which goes to the user's ZUS account as a pension contribution, so it isn't lost, only moved,
  - **all state money** (the welcome payment and the annual top-ups),
  - **capital-gains tax** on the profit (19% at the time of writing, **verify**).
- **Without deductions:**
  - up to 25% for serious illness of the participant, spouse or child,
  - up to 100% for a home deposit (wkład własny) under age 45; it must be paid back (up to 15 years).
- **After 60:** 25% as a lump sum plus 75% in at least 120 monthly instalments is free of capital-gains tax. Other forms exist (instalments only, annuity, term deposit, marital benefit). Savings can also stay on the account.
- Withdrawals are taxed or tax-free as above. A tax-relevant withdrawal also needs a check in `pl-check-tax-office`.

## E. Leaving Poland

No special rule for foreigners was found on mojeppk.pl when this was written (**verify** first: search mojeppk.pl → Strefa wiedzy for "za granicę"). The general rules apply:
- **Keep the account.** The money stays invested in Poland and is paid out after 60 under the normal rules. Keep the institution's portal access and a current address and e-mail, or the user will lose track of it.
- **Early withdrawal (zwrot).** The user gets the deductions in D. The 30% goes to the Polish ZUS account, which matters only if the user will ever receive a Polish pension (or an EU-coordinated one).
- **Before deciding:** compare the two options with real numbers from the account (own contributions, employer part, state part, profit) and ask the institution how payment to a foreign bank account works.
- Tax residence abroad can change where the gain is taxed; point to `pl-check-tax-office` and the double-tax treaty. **Not tax or financial advice.**

## Output

A short summary in the user's language:
- one table row per account: employer, institution, contract date, total contributions, current value,
- the split: own / employer / state,
- the last contribution date and whether it matches the last payslip,
- open points, e.g. a name mismatch, a missing final contribution, or a possible merge of old accounts.

- if relevant: the access status for the institution's portal, the next step for a new job (C) and the options and their numbers (D/E).

Write it into the case log. Not financial advice: the agent explains the rules with sources and the user decides. For individual questions, send the user to the institution or the PPK info line listed on mojeppk.pl.
