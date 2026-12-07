---
name: pl-check-zus
description: Check a person's Polish ZUS / NFZ situation through eZUS (PUE ZUS) and produce a clear summary - contribution history and bases per month, gaps, employer registrations/deregistrations (ZUA/ZWUA), current insurance titles, health insurance status (eWUŚ / IKP), family members reported, sick-pay and unemployment-benefit eligibility (365 days in 18 months). Use on "check my ZUS", "am I insured", "did my employer pay contributions", "ZUS summary".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-05"
  review-after: "2027-06-05"
---

# ZUS / NFZ check and summary

> **Verified 2026-12-05** · review after 2027-06-05 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` first.

## Access

- **eZUS (PUE ZUS):** https://www.zus.pl/portal/obszar-ubezpieczonego.npi (path may change; start from zus.pl → eZUS).
  - The user logs in through login.gov.pl or Profil Zaufany.
- **Health insurance:** pacjent.gov.pl (Internetowe Konto Pacjenta, IKP). It shows the eWUŚ status: green/red, the insurance title, and since when.

## What to collect (read-only, no submissions)

1. **Panel Ubezpieczonego → Dane o składkach** (contribution data):
   - Choose a period: the last 2–3 years, or since the user arrived.
   - Generate the report "Informacja o stanie konta" or the contribution history by month.
   - Download PDFs for each year into `documents/1_source_documents/03_ZUS/` (e.g. `ZUS_skladki_2025.pdf`).
2. **Ubezpieczenia / Płatnicy** (insurance / payers): current and past registrations.
   - For each: payer (employer), the insurance code (kod tytułu, e.g. 0110 = umowa o pracę), date from and date to.
   - After a job ends, the employer's **ZWUA** deregistration should appear. It is often visible only 1–2 weeks later.
3. **Zdrowotne / członkowie rodziny:** health insurance start date, and family members reported to insurance.
4. **Zwolnienia lekarskie (e-ZLA)** and benefits paid (zasiłki), if relevant.
5. **pacjent.gov.pl:** current eWUŚ status.

## Analyse

| Item | How |
|---|---|
| Months with a contribution base | list them; flag gaps or a base of zero |
| **365 days in the last 18 months** with contributions at ≥ the minimum wage | the condition for unemployment benefit (zasiłek dla bezrobotnych); state yes/no with the months counted |
| Last month reported | employers report by the 15th of the next month, so the last month may be missing; say so |
| Insurance titles now | employment ended? health cover lasts about 30 days after the end of insurance; after that the user needs the labour office (KRB), a new employer or voluntary insurance |
| Strange dates | e.g. a health start date that doesn't match the job start; list them as "ask ZUS" |
| Family members | is the spouse/child insured through the user? |

## Output

A summary in the user's language:
- **Status today:** insured yes/no, title, until when.
- **Contribution table:** year, month, base, payer.
- **Eligibility notes:**
  - zasiłek dla bezrobotnych (the 365/18 rule),
  - sick pay (zasiłek chorobowy; waiting period after a job ends),
  - health cover end date.
- **Anomalies and what to ask:** ZUS COT 22 560 16 00, or a message through eZUS.
- **Follow-up dates:** e.g. "check the ZWUA after the 15th".

Save the summary as `documents/3_ready_packages/ZUS_summary_<date>.md` and update the case log.
