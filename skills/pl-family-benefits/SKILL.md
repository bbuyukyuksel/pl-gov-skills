---
name: pl-family-benefits
description: Help a family in Poland (especially foreigners) find and apply online for the main child benefits - świadczenie wychowawcze 800+ (ZUS, eZUS/mZUS/bank/Emp@tia; for most non-EU foreigners, including Blue Card holders, it depends on work/ZUS contributions in the previous month and on the child attending a Polish school), "Aktywny rodzic" (babciowe: aktywni rodzice w pracy 1500 zł, aktywnie w żłobku, aktywnie w domu 500 zł), becikowe (1000 zł one-off at the gmina), zasiłek rodzinny (income-tested), Dobry Start 300+ (school start). Covers who qualifies, deadlines, benefit periods, EU coordination pointers, changes to report and repayment risk. Use on "800+", "800 plus", "świadczenie wychowawcze", "babciowe", "aktywny rodzic", "becikowe", "Dobry Start", "300+", "zasiłek rodzinny", "child benefit Poland", "my 800+ stopped".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-03-07"
  sources: "act-800plus,act-aktywny-rodzic,act-family-benefits,reg-family-benefit-amounts,reg-dobry-start,act-foreigners-benefits-2025,zus-800plus,zus-800plus-changes-2026,zus-aktywny-rodzic,zus-dobry-start,gov-becikowe,gov-aktywny-rodzic"
---

# Family benefits in Poland: 800+, Aktywny rodzic, becikowe, zasiłek rodzinny, Dobry Start

> **Verified 2026-12-07** · review after 2027-03-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first: the user logs in, ticks declarations, types the IBAN and submits. Job loss affects 800+ for foreigners: see `pl-notify-job-change`. Contribution history: `pl-check-zus`.

## 0. Sources (checked 2026-12-07)

| Topic | Source (current text) |
|---|---|
| 800+ | ustawa o pomocy państwa w wychowywaniu dzieci, consolidated text Dz.U. 2026 poz. 508 (ELI `DU/2016/195`); no amendments after it as of today |
| 2025 change for foreigners | ustawa z 12.09.2025, Dz.U. 2025 poz. 1301 (in force 1.02.2026; for 800+ first used for the period from 1.06.2026, its art. 14) |
| Aktywny rodzic | ustawa "Aktywny rodzic", Dz.U. 2026 poz. 532 (ELI `DU/2024/858`); next change Dz.U. 2026 poz. 1123 from 1.01.2028 |
| becikowe, zasiłek rodzinny | ustawa o świadczeniach rodzinnych, Dz.U. 2026 poz. 1240 (ELI `DU/2003/2255`); amounts: rozporządzenie Dz.U. 2024 poz. 1238 (from 1.11.2024) |
| Dobry Start | rozporządzenie RM Dz.U. 2021 poz. 1092, amended by Dz.U. 2026 poz. 866 (from 1.07.2026) |
| Portals | zus.pl pages on 800+, Aktywny Rodzic and Dobry Start; gov.pl "Uzyskaj becikowe" |

The article-by-article quotes are in `sources/verification/pl-family-benefits.md` (repo).

## 1. Intake (ask; don't assume)

1. **Citizenship and residence title** of each parent: Polish, EU/EEA/CH/UK (covered by the coordination rules), or a non-EU card. For a card: what kind (e.g. Blue Card = art. 127; a card with the note "dostęp do rynku pracy"; permanent or long-term EU resident), and its validity.
2. **PESEL** of the parent and of each child. From 1.02.2026 the 800+ form asks for the PESEL and for border/residence document data for foreigners (art. 13 ust. 3).
3. **Children:** dates of birth, do they live with the user in Poland, school/preschool in Poland, any disability decision (orzeczenie).
4. **Work in the previous month** (for each parent): job type and ZUS contribution base (umowa o pracę, zlecenie, own business, maternity/sick leave). Unemployed and registered at the labour office?
5. **Childcare** for 12–35-month-olds: żłobek / klub dziecięcy / dzienny opiekun, grandparent or nanny, or at home.
6. **Family income** (only for zasiłek rodzinny and becikowe), and whether any family member works or gets child benefits in another EU/EEA country.
7. Access: eZUS login (via login.gov.pl / Profil Zaufany), mZUS, bank app, or Emp@tia.

## 2. The benefits

| Benefit | Amount | Who / conditions | Foreigners | Where / how | Period, deadline |
|---|---|---|---|---|---|
| **800+** (świadczenie wychowawcze) | 800 zł/month per child under 18 (art. 4 ust. 3, art. 5 ust. 1) | parent the child lives with and depends on; no income test | see box below | **ZUS, online only** (art. 13 ust. 5): eZUS, mZUS, bank, Emp@tia; forms SW-R (parent) / SW-O (guardian) | period **1 June – 31 May** (art. 18 ust. 1); new-period applications from **1 Feb** (art. 21 ust. 3); new baby: apply **within 3 months** of birth to get it from birth (art. 18 ust. 2a) |
| **Aktywni rodzice w pracy** ("babciowe") | 1500 zł/month (1900 zł for some disabilities) (art. 11 ust. 2) | child aged 12–35 months **not** in żłobek/klub/przedszkole/dzienny opiekun; both parents pay pension contributions on a combined base of ≥ 100% of the minimum wage, each ≥ 50% (≥ 30% for some businesses); a single parent alone ≥ 100% (art. 10) | categories in art. 8 ust. 1 (EU coordination, Blue Card, card with "dostęp do rynku pracy", etc.) | ZUS, online only (art. 33): eZUS, mZUS, Emp@tia, bank | from the month of application, no back-pay (art. 47 ust. 1) |
| **Aktywnie w żłobku** | up to 1500 zł/month (1900 zł), not more than the parent's fee (art. 15 ust. 3) | child in a żłobek / klub dziecięcy / with a dzienny opiekun; ZUS pays the provider directly (art. 15 ust. 9) | the act lists no citizenship categories for this one (verify with ZUS) | ZUS, online | apply within **2 months** of the start of care to get it from the start (art. 47 ust. 3) |
| **Aktywnie w domu** | 500 zł/month per child (art. 20 ust. 1) | child 12–35 months, parent at home or not using the other two (art. 19 ust. 2) | art. 18 ust. 1 categories | ZUS, online | from the month of application (art. 47 ust. 1) |
| **Becikowe** (jednorazowa zapomoga z tytułu urodzenia dziecka) | 1000 zł one-off (art. 15b ust. 1) | income ≤ **1922 zł** per person per month (art. 15b ust. 2); mother under medical care from the 10th week of pregnancy at the latest (doctor's or midwife's certificate) (art. 15b ust. 5–6) | art. 1 ust. 2 of the family-benefits act (includes permanent/long-term EU residents and Blue Card holders) | **gmina** (urząd gminy/miasta or the social-welfare office, OPS) where you live; online via **Emp@tia** with Profil Zaufany (gov.pl) | apply **within 12 months** of birth; late = not considered (art. 15b ust. 3) |
| **Zasiłek rodzinny** (pointer) | 95 / 124 / 135 zł/month by age, plus supplements, e.g. 1000 zł birth supplement (Dz.U. 2024 poz. 1238 §1) | income ≤ **674 zł** per person (764 zł with a disabled child) (same §1); income rules are complex: let the gmina calculate | art. 1 ust. 2 of the family-benefits act | gmina; online via Emp@tia | period **1 Nov – 31 Oct** (art. 3 pkt 10); online applications from **1 July** (paper from 1 Aug) (art. 26 ust. 2a); birth supplement: apply before the child turns 1 (art. 26 ust. 5) |
| **Dobry Start** (300+) | 300 zł once a year per pupil (§5) | child at school, up to age 20 (24 with a disability); not for the preschool "zerówka" year (§4, §6) | §2 (from 1.07.2026 some foreigners must also meet the 800+ work condition, §2 ust. 2; verify which permits) | ZUS, online only (§13): eZUS, mZUS, Emp@tia, bank | **1 July – 30 November**; later = not considered (§26) |

**Rodzinny kapitał opiekuńczy** no longer exists: the "Aktywny rodzic" act repealed it (art. 87) from 1.10.2024. "Aktywnie w domu" replaced it. Old RKO cases: ask ZUS.

### 800+ for non-EU foreigners (since 1.02.2026, checked from the period starting 1.06.2026)

Applies to the foreigners listed in art. 1 ust. 2 pkt 2 lit. c–f. This includes Blue Card holders (art. 127), cards with the note "dostęp do rynku pracy", and UKR-status Ukrainians. EU/EEA/CH/UK citizens under coordination are not affected (ZUS changes page).
- **Work in the previous month** (art. 1 ust. 2a): the benefit for a month is due only if the parent was "aktywny zawodowo" in Poland in the month before. The definition is in art. 2 pkt 1a: e.g. employment or an umowa zlecenie with a contribution base ≥ 50% of the minimum wage, or a business. The rule does not apply if the child is a Polish citizen or has a disability decision.
- **Unemployed parent:** someone with no work in the previous month but health-insured as a registered unemployed person (art. 66 ust. 1 pkt 24 of the health-care act) gets **3 months** (6 months with 3+ children). This is allowed once per period (art. 1 ust. 2b–2c). Register at the labour office quickly: see `pl-notify-job-change`.
- **School:** the child must be meeting compulsory preschool/school/education duties, as checked in the education database (SIO) (art. 1 ust. 2d). Otherwise ZUS suspends payment (art. 23 ust. 3a).
- **Monthly check:** ZUS pays only after verifying the previous month (art. 21 ust. 1a). It may suspend payment if residence in Poland is in doubt (art. 1 ust. 2f). Border Guard entry/exit data is shared with ZUS (art. 1 ust. 2g).
- Is a permanent-residence or long-term EU resident card affected? It depends on whether it counts under lit. d (verify with ZUS: 22 560 16 00).

## 3. Applying online, step by step

**800+, Aktywny rodzic, Dobry Start (ZUS):**
1. Check eligibility with the table and box above. Tell the user which benefit and form fit (SW-R for a parent).
2. Hand-off: the user logs into eZUS (zus.pl → eZUS, via login.gov.pl), mZUS or their bank app. A bank or Emp@tia application creates the eZUS profile automatically (art. 13 ust. 5a).
3. Prepare the data: PESELs, the residence card (number, dates), border document (foreigners), e-mail, phone, and the work/insurance data for the previous month. For EU links: the foreign ID number, the employer abroad (art. 13 ust. 3a).
4. Fill the form together; read back every field (`pl-gov-basics` §5). The **user** types the account number, ticks the declarations (they are made under criminal liability, art. 13 ust. 2a) and signs/sends.
5. Save the confirmation (UPO / potwierdzenie) in `documents/2_submissions/NN_ZUS_800plus_<date>/proofs/`.
6. A grant needs no decision: a notice appears in eZUS (art. 13a ust. 1–2). Letters count as delivered after **14 days** in eZUS even if unread (art. 13a ust. 6). A defect notice gives **14 days** to fix the application (art. 19 ust. 1).
7. Appeal against a refusal: 14 days to the Prezes ZUS (ZUS 800+ page).

**Becikowe, zasiłek rodzinny (gmina):** gov.pl → "Uzyskaj becikowe" → the user clicks "ZŁÓŻ WNIOSEK", which leads to **Emp@tia** (login: Profil Zaufany or a qualified signature). Attach scans of the medical-care certificate and the residence card. The decision comes from the gmina. Appeal: **14 days** to the SKO, the local appeals board (gov.pl page). The gmina may also pay its own extra baby bonus: ask the urząd.

**Timing tips:**
- 800+: apply for the next period between 1 Feb and 30 Apr to be paid by 30 June (art. 21 ust. 4). Applying 1 July or later means no back-pay for June (art. 18 ust. 2; ZUS page).
- Dobry Start: apply in July or August to be paid by 30 Sept (§27).

**EU/EEA coordination (pointer only):** if a parent works or lives in another EU/EEA/CH/UK state, the **voivode** decides which country pays first (800+: art. 11, 16; Aktywny rodzic: art. 25, 43). If Poland does not pay first, ZUS pays the Polish amount anyway (art. 5 ust. 2b; how this offsets against the other country's benefit: verify). A similar benefit from a **non-EU** country rules out 800+ (art. 8 ust. 1 pkt 4).

## 4. Changes to report, and repayment risk

| Benefit | Report what | Deadline / where |
|---|---|---|
| 800+ | any change to the data in the application: address, moving abroad, the child leaving, job loss (foreigners), custody | **7 days**, in eZUS (art. 20 ust. 1) |
| Aktywny rodzic | same, plus: the child starts or stops żłobek, a parent stops working, the fee changes | **7 days**, in eZUS (art. 46 ust. 1) |
| Dobry Start | changes to the application data | **7 days**, in eZUS (§25) |
| Zasiłek rodzinny, becikowe | family size, income gained, other changes | **immediately** ("niezwłocznie"), to the gmina (art. 25 ust. 1) |

- **Living in Poland** is a condition for all of them for the whole period (800+ art. 1 ust. 3; Aktywny rodzic art. 8 ust. 2, 18 ust. 2; family benefits art. 1 ust. 3), unless the coordination rules say otherwise.
- **Repayment:** benefits paid without a right to them must be returned, **with statutory interest** unless the paying office made the error (800+ art. 25 ust. 1–3; Aktywny rodzic art. 52; family benefits art. 30).
  - For 800+, ZUS can deduct the debt from 800+, Dobry Start, Aktywny rodzic and ZUS benefits (art. 25 ust. 7).
  - No repayment decision is issued once 2 years have passed since the payment (art. 25 ust. 6).
  - ZUS may waive the debt or allow instalments in special circumstances (art. 25 ust. 10).
- **A foreigner who loses a job:** 800+ is due for a month only if the parent worked in the month before (art. 1 ust. 2a; how a part-month counts: verify), so it stops one month after the work ends, unless the 3/6-month unemployed rule applies. Report it within 7 days. Don't spend payments made after that.

## 5. Output

A summary in the user's language:
- **Eligibility table:** benefit · yes / no / unclear · why (article) · amount · next date.
- **To do:** which application, where, by when, and what documents. Add hand-offs for login, signature and IBAN.
- **Risks:** the work condition (month by month), the school check, the residence check, changes to report.
- **Questions for ZUS (22 560 16 00) or the gmina:** everything marked (verify).
- Footer: "Rules as of 2026-12-07".

Save it as `documents/3_ready_packages/Family_benefits_summary_<date>.md` and update `CASE_LOG.md`. Add dated reminders: 1 Feb (800+ renewal), 1 July (Dobry Start, zasiłek rodzinny online), 12 months after a birth (becikowe), and the child's 12th month (Aktywny rodzic).

## 6. Hard rules

- Never submit, sign, tick declarations or type an IBAN, password or code for the user (`pl-gov-basics` §1).
- Don't promise eligibility. ZUS and the gmina decide, and ZUS checks 800+ for foreigners every month.
- Never advise hiding work abroad, a move out of Poland, or a benefit from another country. All of these lead to repayment with interest and possible criminal liability (art. 13 ust. 2a).
- Amounts and thresholds change by regulation; re-check them before relying on them. The zasiłek rodzinny amounts are reviewed every 3 years (art. 19; next round: verify). The Aktywny rodzic changes take effect 1.01.2028 (Dz.U. 2026 poz. 1123).
- Use official sites only: zus.pl, gov.pl, empatia.gov.pl, the gmina's own site. Don't name or invent buttons that aren't confirmed on the page.
