---
name: pl-sick-leave
description: Explain and check sick leave in Poland (zwolnienie lekarskie, L4, e-ZLA) for employees, contractors on umowa zlecenia with voluntary sickness insurance, the self-employed (JDG) and people registered as unemployed. Covers how the e-ZLA reaches the employer and ZUS, how to see it in eZUS (PUE ZUS), who pays and how much (wynagrodzenie chorobowe from the employer for 33/14 days, then zasiłek chorobowy from ZUS; 80 % / 100 %), waiting periods (30/90 days), the benefit basis, the 182/270-day limit, świadczenie rehabilitacyjne, sick pay after the job ends (art. 7, 14 days, 91 days), care allowance (zasiłek opiekuńczy) for a child or family member, what is forbidden during sick leave, ZUS/employer controls and the 2026 amendments, and the labour-office (PUP) duties of the unemployed. Use on "I'm on L4", "sick pay Poland", "e-ZLA", "zwolnienie lekarskie", "zasiłek chorobowy", "zasiłek opiekuńczy", "who pays my sick leave", "can I work on sick leave", "ZUS control", "sick after my contract ended".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-06-07"
  sources: "sickness-benefits-act,labour-code,labour-market-act,zus-sick-benefit-eligibility,zus-sick-benefit-who,zus-ezla-employee,zus-ezla-self-employed,zus-ezla-after-insurance,zus-ezla-overview,zus-ezla-export,zus-sick-leave-control"
---

# Sick leave (L4 / e-ZLA): pay, rules and checks

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first. This skill explains and checks; it does not file anything for the user. Laws are quoted from the consolidated text of the **ustawa zasiłkowa** (Sickness Benefits Act, Dz.U. 2026 poz. 854, "u.z." below) and the **Kodeks pracy** (Labour Code, "KP", Dz.U. 2026 poz. 1245).

## 0. Sources

- `sickness-benefits-act`: ustawa z 25.06.1999 o świadczeniach pieniężnych z ubezpieczenia społecznego w razie choroby i macierzyństwa (ELI DU/1999/636). Amendments to watch: Dz.U. 2026 poz. 26 (parts in force 27.01.2026, 13.04.2026, **1.01.2027**), poz. 441 (1.07.2026), poz. 1123 (**1.01.2028**).
- `labour-code`: KP art. 92 (ELI DU/1974/141).
- `labour-market-act`: ustawa o rynku pracy i służbach zatrudnienia (ELI DU/2025/620), art. 65, 238, 239.
- zus.pl pages on zasiłek chorobowy, e-ZLA and controls (ids in `sources.json`).

## 1. Intake (ask once, log in the case log)

| Ask | Why |
|---|---|
| Insurance title(s): umowa o pracę, umowa zlecenia (with or without **dobrowolne ubezpieczenie chorobowe**, voluntary sickness insurance), JDG, registered unemployed, several at once | decides who pays, the waiting period and the basis |
| Start date of the insurance and any gap > 30 days before it | waiting period (§3) |
| Age (50+ from the year after the 50th birthday) | 33 vs 14 days of employer pay |
| Sick days already used this calendar year, with any employer | the 33/14-day counter |
| Number of people the payer insures (≤ 20 or > 20) | ZUS or the employer pays the zasiłek |
| e-ZLA dates and letter codes (A–E), pregnancy, accident on the way to work | rate and limits |
| Has the job/contract ended, or will it during the sick leave? | §5 |
| For care: age of the child, reason, who else lives in the household | §6 |

## 2. Who pays what

**Terms:** *wynagrodzenie chorobowe* = sick pay from the employer's own money (KP art. 92); *zasiłek chorobowy* = sickness benefit from the ZUS fund; *płatnik składek* = the contribution payer (employer/client).

| Status | Days 1–33 of the year (1–14 if 50+) | After that | Who pays the zasiłek |
|---|---|---|---|
| Employee (umowa o pracę) | **wynagrodzenie chorobowe**, 80 % (KP art. 92 § 1 pkt 1); 100 % in pregnancy, after an accident on the way to/from work, or as a donor (§ 1 pkt 2–3) | **zasiłek chorobowy** (KP art. 92 § 4) | employer if it insures > 20 people, otherwise ZUS (u.z. art. 61 ust. 1) |
| Zleceniobiorca with voluntary sickness insurance | no employer sick pay: zasiłek from day 1 (zus.pl) | zasiłek | same rule: payer > 20 insured, else ZUS |
| Zleceniobiorca without sickness insurance | nothing | nothing | – |
| JDG with voluntary sickness insurance | zasiłek from day 1 | zasiłek | ZUS (art. 61 ust. 1 pkt 2 lit. b); **blocked** while the ZUS debt is > 1 % of the minimum wage; pay it off within 6 months or the right lapses (art. 2a) |
| Registered unemployed with zasiłek dla bezrobotnych | the PUP keeps paying the unemployment benefit (rynek pracy art. 238 ust. 1) | same | PUP, not ZUS (§5) |

- 33 / 14 days are **summed over the calendar year**, also across employers (KP art. 92 § 1, zus.pl). 50+ applies from the year after the 50th birthday (§ 5).
- **Rate of zasiłek chorobowy:** 80 % of the basis (u.z. art. 11 ust. 1); 100 % in pregnancy, for donors, after an accident on the way to/from work (ust. 2). Paid for every day, weekends included (ust. 4). The current text has **no separate hospital rate** (art. 11 ust. 1 as worded since 1.01.2022); guides quoting 70 % for hospital stays are out of date (verify for leave that started before 2022).
- Alcohol abuse (code C): no zasiłek for the first 5 days (art. 16). Intentional crime: none at all (art. 15).
- **Basis (podstawa wymiaru):**
  - Employee: the average monthly pay of the **12 calendar months** before the month the illness started (art. 36 ust. 1), after the employee's social contributions are deducted (art. 3 pkt 3). With a shorter insurance, use the full calendar months worked (art. 36 ust. 2). Ill in the first month: the contractual monthly pay (art. 37). The daily basis is 1/30 (art. 36 ust. 3).
  - Full-time minimum: the minimum wage minus 13.71 % (art. 45).
  - Non-employees (zlecenie, JDG): the average monthly declared/contract base minus 13.71 % (art. 3 pkt 4, art. 48). A JDG insured < 12 months has a special formula (art. 48a).
  - The basis is not recalculated if the gap between benefits is shorter than one calendar month (art. 43).
- **Invented example:** a steady gross salary of 7,000 zł → basis 7,000 × 0.8629 = 6,040.30 zł → 80 % = 4,832.24 zł a month → 161.07 zł a day. An income-tax advance is then deducted (verify on the payslip).

## 3. Conditions and periods

| Rule | Value | Source |
|---|---|---|
| Waiting period (okres wyczekiwania), compulsory insurance (employee) | 30 days of uninterrupted sickness insurance | art. 4 ust. 1 pkt 1 |
| Waiting period, voluntary (zlecenie, JDG) | 90 days | art. 4 ust. 1 pkt 2 |
| Earlier insurance counts if the gap was ≤ 30 days (or parental/unpaid leave, military service) | | art. 4 ust. 2 |
| No waiting period: graduates insured within 90 days of finishing school/university, accident on the way to work, ≥ 10 years of compulsory insurance | | art. 4 ust. 3 |
| Sick during the waiting period | no zasiłek and no employer sick pay (KP art. 92 § 3 pkt 2); those days don't count towards the 182 | art. 9 ust. 3 |
| Maximum (okres zasiłkowy) | **182 days**; **270** for tuberculosis (code D) or in pregnancy (code B) | art. 8 ust. 1 |
| Breaks | earlier sick periods count if the break was ≤ 60 days, **whatever the illness** | art. 9 ust. 2 |
| Days paid by the employer | count towards the 182 | art. 12 ust. 1 |
| Several titles | from **1.01.2027**: one benefit period for all titles | art. 9 ust. 4 |
| Still unfit after 182/270 days | **świadczenie rehabilitacyjne** (rehabilitation benefit) if treatment promises recovery: up to 12 months; 90 % for 3 months, then 75 % (100 % in pregnancy); a ZUS doctor decides | art. 18, 19 |
| Claim deadline | 6 months after the last day of the period (3 years if the payer/ZUS erred) | art. 67 |
| Payment | at the payroll date, or by ZUS when the right is established; at the latest 30 days after the last fact is clarified | art. 64 ust. 1 |

## 4. How the e-ZLA travels, and checking it in eZUS

1. The doctor issues the **e-ZLA** electronically and sends it to ZUS (u.z. art. 55 ust. 1–2). With no PESEL, the passport number and date of birth are used (art. 55 ust. 3 pkt 2).
2. ZUS shows it to the payer on the payer's eZUS profile **no later than the next day**, without the disease code (art. 58 ust. 1). The employee normally hands in nothing (zus.pl).
3. A **printout** is needed only on request, or when the payer has no eZUS profile; then the user delivers it to that payer, who must have said so in writing on day 1 (art. 55a ust. 6, art. 58 ust. 5, art. 62).
4. "Tryb alternatywny" (no internet/signature): a paper certificate on the day of the visit; the doctor uploads it within 3 working days (art. 55a ust. 7, 9). Deliver it to the payer unless it is already visible in eZUS (zus.pl).
5. **ZUS never pays a zasiłek automatically**; it needs an application (zus.pl):
   - Employees and zleceniobiorcy paid by ZUS: the payer sends **Z-3** (employee) or **Z-3a** (other titles) to ZUS within 7 days (art. 61b ust. 5, zus.pl).
   - JDG: file **ZAS-53** (insured person's account) or **Z-3b** (payer account) in eZUS. For later e-ZLAs of the same illness, a printout can replace the application (zus.pl).
   - The period runs past the end of insurance: add **Z-10** (zus.pl).
6. Errors in an e-ZLA are corrected by the doctor within 3 working days of being told (art. 58a).

**In eZUS (read-only, the user logs in):** open the insured person's panel and its list of sick notes (menu names change; verify on screen). Check for each e-ZLA: dates, the payer's NIP (one note per title, §7), the letter codes, "chory powinien leżeć / może chodzić" (art. 55 ust. 3 pkt 7) and the status (Wystawione, Anulowane, Skorygowane, Wsteczne…, zus.pl). Processed notes can be exported as XML/CSV (zus.pl). Save the PDFs/XML to `documents/1_source_documents/03_ZUS/`. For contributions and benefits paid, use `pl-check-zus`.

**If something is wrong:** an unpaid zasiłek → ask the payer, then apply to ZUS to establish the right (art. 63). Appeal a ZUS decision to court within 1 month, through the ZUS unit that issued it (zus.pl). Helpline: ZUS COT 22 560 16 00.

## 5. After the job ends, and the unemployed

**Zasiłek after the insurance ends** (paid by ZUS: art. 61 ust. 1 pkt 2 lit. d):
- **Sick before the end:** the zasiłek continues for the same uninterrupted illness (art. 6 ust. 1, zus.pl).
- **Sick after the end (art. 7):** only if the illness lasts **≥ 30 days without a break** and starts **within 14 days** of the end of insurance. For an infectious disease with a longer incubation, the limit is 3 months (code E).
- **Limit:** at most **91 days** after the end (not for tuberculosis, pregnancy or donors) (art. 8 ust. 2). The basis is capped at 100 % of the average wage (art. 46).
- **No zasiłek after the end (art. 13 ust. 1–2) if the person:**
  - has a pension (emerytura or renta);
  - keeps or starts paid work that gives sickness insurance or sick pay;
  - did not finish the waiting period;
  - **is entitled to zasiłek dla bezrobotnych**; or
  - had already used up the full zasiłek period before the insurance ended.
- **Documents:** ZAS-53 (or the e-ZLA printout) plus **Z-10** to ZUS (zus.pl). The art. 17 rules (§7) apply too (art. 17 ust. 4).

**Registered unemployed (bezrobotny), labour-market act:**
- **Tell the PUP within 2 days** of the date the certificate was issued, and **deliver the printout/certificate within 7 days** of receiving it (art. 239 ust. 2). The starosta may accept it late in justified cases (ust. 3).
- Not delivering it means **loss of unemployed status from the first day of illness** (art. 65 ust. 1 pkt 8).
- 180 days of continuous illness (breaks < 30 days count as continuous) also ends the status (art. 65 ust. 1 pkt 7). This does not apply to pregnancy-related illness (art. 66 ust. 1).
- The unemployment benefit continues during documented illness (art. 238 ust. 1).
- Job loss, PUP registration and voivode notice: `pl-notify-job-change`. Health cover: `pl-check-zus`.

Work permits: a sick leave doesn't end the job or the residence title, but a job that ends during it does. Then follow `pl-notify-job-change`.

## 6. Care allowance (zasiłek opiekuńczy)

| Who needs care | Limit per calendar year | Source |
|---|---|---|
| Child < 8: unexpected closure of nursery/kindergarten/school, nanny ill, the other parent giving birth, ill or in hospital | 60 days (shared pool with the next row) | art. 32 ust. 1 pkt 1, art. 33 ust. 1 pkt 1 |
| Sick child < 14 | 60 days | art. 32 ust. 1 pkt 2 |
| Sick child < 18 with a severe-disability certificate (orzeczenie) | 30 days | art. 32 ust. 1 pkt 2a–2b, art. 33 ust. 1 pkt 1a |
| Other sick family member (spouse, parents, in-laws, grandparents, grandchildren, siblings, child > 14) **living in the same household** | 14 days | art. 32 ust. 1 pkt 3, ust. 2; art. 33 ust. 1 pkt 2 |

- Overall cap: **60 days a year** per family, whoever takes it and however many children; 30 if only the 30/14-day groups are cared for (art. 33 ust. 2–3).
- **80 %** of the basis, for every day (art. 35). There is no employer-paid phase: it is a zasiłek from the payer (> 20 insured) or ZUS.
- Not due if another household member can provide care, **except for a sick child under 2** (art. 34).
- Requires sickness insurance (art. 1); the 30/90-day waiting period in art. 4 is written for zasiłek chorobowy only (verify with ZUS for a new contract).
- The same no-work rules and controls apply (art. 35 ust. 2, art. 68a ust. 2).
- From **1.01.2028**, the list of childcare closures in art. 32 ust. 1 pkt 1 lit. a is widened (Dz.U. 2026 poz. 1123).

## 7. During sick leave: what is forbidden, and controls

Rules in force since **13.04.2026** (Dz.U. 2026 poz. 26):
- **No paid work** (praca zarobkowa): any income-earning activity under any contract. The only exception is incidental acts forced by important circumstances, and **an employer's instruction is never such a circumstance** (art. 17 ust. 1a).
- **No activity against the purpose** of the leave: anything that hinders or prolongs treatment or recovery. Normal daily activities are allowed (art. 17 ust. 1b).
- **Consequence:** loss of the zasiłek **for the whole sick leave** (art. 17 ust. 1). The employer's sick pay is also lost (KP art. 92 § 3 pkt 2). Amounts already paid are reclaimed (art. 66 ust. 2).
- **Several titles:** the sick leave covers each title, with a separate note per title (art. 17 ust. 1c). From **1.01.2027**, at the person's request no note is issued for a title where the work is still possible. The person must then tell that payer about the sick leave from the other title (art. 17 ust. 1d–1e).
- **Address:** give the doctor the address where you will stay. Report a change to the payer and ZUS within **3 days** (art. 59 ust. 5d–5e).

**Controls (art. 68–68f):**

| Who | What | Source |
|---|---|---|
| ZUS | anyone, also after the insurance has ended | art. 68 ust. 1, 1b |
| Employer insuring > 20 people | those it pays zasiłek to | art. 68 ust. 1a |
| Any employer | during its own 33/14-day sick pay | art. 68 ust. 1d |
| ZUS doctor (lekarz orzecznik) | may call for an examination. Missing it, or not sending results, voids the note from the next day; the doctor may shorten the leave | art. 59 ust. 3, 6, 7, 10 |
| ZUS formal check | whether the certificate was issued correctly | art. 68f |

- **Procedure:** the controller shows a written authorisation and ID (art. 68b–68c). Controls may take place at home, at the stay address, at another workplace or at the business (art. 68c ust. 1). The person must allow the control and give explanations (art. 68d). The protocol comes in 2 copies, and **objections can be filed within 7 days** (art. 68e ust. 2, 4).
- **ZUS decides** doubts and the right to benefit (art. 68 ust. 1e, art. 68e ust. 7).
- Not being at home is not a breach if there was a good reason, such as a doctor's visit (zus.pl). The controller may not ask about the illness (zus.pl).

## 8. Output

A short summary in the user's language:
- **Status:** title(s), the waiting period met yes/no, who pays, and since when.
- **Money:** basis, rate, daily/monthly amount (show the calculation, mark it as an estimate), and the days used this year (33/14 and 182/270 counters).
- **To do, with dates:** e.g. "PUP: notify by <date>, deliver by <date>", "Z-10 + ZAS-53 to ZUS", "check eZUS on <date>".
- **Risks:** work during the leave, missed ZUS exam, the debt rule (JDG), the end of the job.
- Footer: "Rules as of 2026-12-07" (see `pl-gov-basics` §6).

Save it as `documents/3_ready_packages/Sick_leave_summary_<date>.md` and update the case log.

## 9. Hard rules

- Never advise working, or "keeping the e-ZLA but doing a little work", during sick leave. Explain art. 17 instead.
- Don't diagnose, and don't suggest asking a doctor for a backdated or longer note. The diagnosis and the length of leave are the doctor's call.
- Don't fill in or send ZAS-53, Z-10 or replies to ZUS for the user. Draft them; the user checks, signs and sends (`pl-gov-basics` §1).
- Amounts are estimates. The payer/ZUS decision counts; disputes go to ZUS, then to court.
- Health data is sensitive: keep the e-ZLA disease code (numer statystyczny) out of summaries unless the user asks.
- Re-check anything dated 2027 or 2028 above once it is in force; amendments after the 2026 consolidated text are listed in §0.
