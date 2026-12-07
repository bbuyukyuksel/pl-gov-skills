# PIT-11 review: is the employer's (or payer's) tax information correct?

Checked on 2026-12-07 against the published **PIT-11(29)** form and its objaśnienia (MF BIP [gov.pl/web/finanse/pit-11](https://www.gov.pl/web/finanse/pit-11); local copy `sources/forms/tax-year-2025/PIT-11_29_formularz.pdf`, manifest id `pit11-form-29`) and the PIT act (consolidated text Dz.U. 2026 poz. 592 and its later amendments, manifest id `pit-act`). **Field numbers ("poz.") belong to variant 29.** If the PIT-11 in hand has another variant number (top right, e.g. "PIT-11(30)"), read that form's fields and tell the user the variant changed.

The goal is a calm, line-by-line comparison that ends in one of three results:
- **OK**,
- **explainable difference** (say why),
- **probable error**: draft a polite request to the payer for a **korekta PIT-11** (art. 81 Ordynacja podatkowa), which the user sends.

The agent never edits or files anything for the user.

## 0. Collect

- Every PIT-11 for the year. Each payer issues its own: employer(s), mandate contracts, the labour office (powiatowy urząd pracy) for unemployment benefit.
  - **ZUS does not issue a PIT-11** for benefits it pays directly (sick, maternity or rehabilitation benefit after the job ended, pensions): it issues **PIT-11A** or **PIT-40A**. Collect those too; they are checked the same way but are not covered field by field here.
  - **Several PIT-11s from the same payer are not added together** unless they are corrections. Each carries a running "Nr informacji" (poz. 5) and covers only its own period (objaśnienia 2–3).
  - Download them from e-Urząd Skarbowy → Dokumenty / Twój e-PIT, or ask the payer.
- Payslips for the year (at least December, or the last one), the termination settlement if the job ended, and benefit letters.
- The eZUS contribution data for the year: "Informacje o podstawach i składkach" (see `pl-check-zus`).
- Deadlines (form header): the payer sends PIT-11 to the **taxpayer by the end of February** and to the tax office by the end of January. If the job ended during the year, the user can ask in writing **during that year** and gets it **within 14 days** (art. 39 ust. 1). After the end of February the normal route is: ask the payer in writing, then tell the tax office; the PIT-11 may already be visible in e-Urząd Skarbowy.

## 1. Identity and status (parts A–C)

| Check | Why it matters |
|---|---|
| Name, PESEL/NIP, date of birth, **address** (poz. 16–27) | A wrong address can route it to the wrong tax office. A wrong PESEL means Twój e-PIT won't pre-fill it. |
| poz. 6: the tax office | It should be the user's office (art. 45 ust. 1b: residence **on the day the return is filed**). An old office after a move isn't fatal, but note it. |
| **poz. 11 residency**: 1 = resident, 2 = non-resident | Someone who lives in Poland is usually a **resident** (art. 3 ust. 1a: centre of personal or economic interests here, or more than 183 days in the year). Non-residents are taxed only on Polish income and lose joint filing and most reliefs (e.g. the child relief); on civil contracts the payer may withhold a 20% flat tax instead of scale advances. A mismatch is often onboarding data that was never updated, but someone who arrived mid-year can **legitimately** be non-resident, and a tax treaty's tie-breaker or a certificate of residence given to payroll can decide it. **Flag a mismatch and ask; don't call it an error by default.** |
| poz. 13–15 (foreign ID) | Filled only for non-residents. Empty for residents. |

## 2. Costs of earning income (part D, poz. 28, and column c)

Standard employee costs (KUP, art. 22 ust. 2):
- **250 zł per month, max 3,000 zł a year**, for one employment;
- **300 zł per month, max 3,600 zł**, if the user lives outside the town where the workplace is (and gets no separation allowance);
- several employments at once: max 4,500 zł (or 5,400 zł commuting).

Checks:
- Is the box in poz. 28 right (one vs. more employments, raised for commuting)?
- **Months × 250/300**: someone employed for 11 months gets 11 × 250 = 2,750 zł, not 3,000.
- Remote work and commuting: the raised 300 zł depends on where the user *lives* versus the workplace's town. It is a judgement call when the contract names a remote location; flag it and don't decide.
- If commuting by bus, train, ferry or city transport cost more than the KUP, the user can claim the actual cost in the **annual return**, documented **only by personal (named) periodic tickets** (art. 22 ust. 11). It is not a PIT-11 error.
- **Creative costs (50%, art. 22 ust. 9 pkt 3)**, common for software developers and creators:
  - the revenue they were applied to is shown in poz. 34 (row 1) or 41 (row 2);
  - the 50% is calculated after deducting the social contributions;
  - the yearly total of 50% costs is capped at the **upper limit of the first tax bracket** (art. 22 ust. 9a; 120,000 zł at the time of writing);
  - and when the young-person, return, 4+ family or senior exemption is used, **the 50% costs plus that exempt revenue together** may not exceed that same limit (art. 22 ust. 9aa). Check both.
  - Check against the contract and payslips: was the share of copyright work agreed and applied every month?

## 3. Revenue, income, advances (part E)

| Row | What it holds |
|---|---|
| 1 | employment income (with exceptions for rows 2/3) |
| 2 | under-26 income where tax **was** withheld (young-person exemption not applied, or above the limit) |
| 3 | income after retirement age, where tax was withheld |
| 5 | personal activities, e.g. umowa o dzieło |
| 6 / 7 / 8 | umowa zlecenia (general / under 26 / after retirement age) |
| 9 | copyright revenue paid outside employment |
| 12–14 | maternity benefit |
| 15 | **other**, e.g. **sick pay (zasiłek chorobowy) paid by the employer**, FGŚP benefits |

**Revenue (column b) should include** everything taxable that was paid in the year:
- salary, bonuses,
- **odprawa** (severance), **ekwiwalent** for unused leave,
- sick pay from the employer (wynagrodzenie chorobowe in row 1; ZUS-type zasiłek in row 15),
- taxable benefits: private medical care paid by the employer, multisport card, company car for private use,
- the **employer's PPK contribution** (it is the employee's taxable income).

Exempt income is **not** in column b (objaśnienie 13), except treaty-exempt income, shown in column e.

**Cash basis:** revenue counts when **paid** (or made available), not when earned. A December salary paid on 10 January belongs to next year's PIT-11. This is the most common "difference" and is not an error; check the payment dates on the payslips.

**Cross-check with ZUS** (eZUS → Informacje o podstawach i składkach, same payer, same year):
- The pension/disability base (emerytalne/rentowe) is usually close to the row-1 revenue, but **not equal**:
  - it stops at the **annual cap of 30 × the projected average wage** (high earners),
  - some items are in one and not the other: e.g. the employer's PPK contribution is taxable but excluded from the ZUS base (art. 26 ust. 5 of the PPK act, **verify**); some benefits are exempt from ZUS, and sick pay or zasiłek carry no pension contributions;
  - payment-date effects around the year boundary (a December salary paid in January) can shift one month between years in both systems; compare month by month.
- Differences of exactly one month's salary usually mean a payment-date shift.

**Advances (column f)** = the sum of "zaliczka na podatek" on all payslips **paid** in the year. Sick pay and salary advances are reported only once (objaśnienie 15).

**Young-person relief (ulga dla młodych, art. 21 ust. 1 pkt 148):**
- under 26: exempt revenue shown in **poz. 109–113**;
- the shared limit with the return-to-Poland, 4+ family and senior reliefs (poz. 109 + 114) is **85,528 zł**.
- Compare each **payment date** (not the month the work was done) with the user's **26th birthday**: revenue paid after the birthday is taxable and belongs in row 1. Payments on or just around the birthday itself: check the MF guidance before calling it an error.

**Return relief (ulga na powrót) / 4+ family / senior (art. 21 ust. 1 pkt 152–154):**
- shown in poz. 114–120 if the user filed a declaration with the payer;
- if not, the income sits in row 1 and the relief can still be claimed in the **annual return** (PIT-37/36). Not a PIT-11 error.
- The **return relief** has its own conditions (e.g. Polish citizenship, a Karta Polaka or Polish origin, and at least 3 years of non-residence before moving): most foreigners don't qualify. Don't suggest it without checking art. 21 ust. 1 pkt 152 and ust. 43.

## 4. Contributions (poz. 95–97, 122)

- **poz. 95, employee social contributions:**
  - pension 9.76% + disability 1.5% on the capped base, plus sickness 2.45% on the uncapped base, for the same payer and year;
  - estimate it from eZUS: 11.26% × the emerytalne base + 2.45% × the chorobowe base, then compare. Differences beyond a few złoty need an explanation.
- **poz. 96, 97:** contributions tied to under-26 or exempt income. They are not deducted again.
- **poz. 122, health contribution (9%):** since 2022 it is **not deductible** from tax. It matters only for the extra **child-relief refund** (art. 27f ust. 9).
- **poz. 123:** trade-union fees deducted by the payer; deductible from income up to **840 zł a year** (art. 26 ust. 1 pkt 2c).

## 5. Typical findings and what to do

| Finding | Likely cause | Action |
|---|---|---|
| Marked non-resident (poz. 11 = 2) though the user lives in Poland | onboarding data never updated, or a deliberate choice (arrival mid-year, treaty tie-breaker, residence certificate) | ask payroll why. If it is wrong, request a korekta and give a certificate of residence or a written statement. Meanwhile **don't accept Twój e-PIT blindly** |
| KUP 3,000 although the job lasted only part of the year | the payer applied the yearly maximum | the maximum is 250 zł × the months with employment income; if it is higher, ask for a korekta. The annual return can use the correct amount |
| Revenue ≠ sum of payslips | payment-date shift, benefits, PPK | rebuild the sum by **payment date** before calling it an error |
| odprawa or ekwiwalent missing | paid after year-end, or omitted | check the payment date, then ask payroll |
| two PIT-11s from one employer that look like duplicates | an in-year PIT-11 after the job ended plus a year-end one | read "Nr informacji" and the period. Not summed unless they are corrections |
| no PIT-11 by early March | sent to an old address or e-mail | ask in writing. The written request has a 14-day deadline if the job ended during the year |

**Requesting a correction:**
1. Draft a short, polite e-mail **in the payer's language** (Polish or English) naming the field (poz.), the expected value and the evidence: payslip months, ZUS data.
2. The user sends it.
3. The corrected PIT-11 (poz. 7 = "korekta") replaces the old one in Twój e-PIT **only while the user has not filed yet**. If the return was already filed or accepted, the user files a **correction of their own return** (art. 81 Ordynacja) based on the corrected PIT-11.
4. If the deadline (30 April) is close, the user files their own return on **correct** data and keeps the evidence. A later correction of the return is possible (art. 81 Ordynacja).

## 6. Output

A table **field → value on PIT-11 → expected value → source → verdict (OK / explained / error)**, plus a list of drafts. Save it as `documents/3_ready_packages/PIT-11_review_<payer>_<year>.md` and add a line to the case log. No personal data leaves the user's machine.
