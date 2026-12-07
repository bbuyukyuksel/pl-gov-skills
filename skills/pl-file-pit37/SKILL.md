---
name: pl-file-pit37
description: Help an employee who is taxed in Poland (incl. foreigners) prepare and file the annual PIT-37 in Twój e-PIT (e-Urząd Skarbowy). Covers whether to accept, edit or reject the pre-filled return; whether PIT-37 fits at all or PIT-36 / PIT-38 is needed (foreign salary, JDG, investments); joint filing with a spouse (incl. a spouse with no Polish income, living abroad or resident in another EU/EEA state); single-parent filing; the PIT/O reliefs (child relief and the extra refund up to contributions, internet, donations, blood donation, rehabilitation, IKZE, union dues, thermo-modernisation); 1.5% for an OPP; paying tax due; refunds; and korekta. Checked against the MF PIT-37 and PIT/O brochures for 2025 and the PIT act. The user signs and submits. Use on "PIT-37", "Twój e-PIT", "file my taxes Poland", "roczne rozliczenie", "joint tax return with my wife/husband", "ulga na dzieci", "tax refund Poland", "1.5% OPP", "korekta PIT".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  valid-for-tax-year: "2025"
  review-after: "2027-02-15"
  sources: "pit37-brochure-2025,pit37-form-31,pito-brochure-2025,pito-form-30,pit36-brochure-2025,pit-act,podatki-pit-forms,podatki-pit-forms-new"
---

# Annual PIT-37 in Twój e-PIT

> **Verified 2026-12-07** · review after 2027-02-15 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first. Use `pl-check-tax-office` to check the PIT-11s and the competent office, and `pl-report-extra-income` for investments.

> **Not tax advice.** Cite the source for every number. Anything marked **(verify)** or "judgement call" goes to the user, and if the money matters, to KIS (22 330 03 30) or a doradca podatkowy (licensed tax adviser).

## 0. Sources of truth (re-read every season)

| Source | Use |
|---|---|
| MF **"Broszura informacyjna do PIT-37"** for the tax year (podatki.gov.pl → Podatki osobiste → PIT → Formularze PIT; 2025: `broszura-pit-37-za-2025-r.pdf`) | who files, joint and single-parent conditions, each part A–Q |
| **PIT-37 form** of that year: for 2025 it is **PIT-37(31)** | field numbers ("poz."). **They change between variants.** All poz. below are PIT-37(31) |
| MF **"Broszura informacyjna do PIT/O"** + the **PIT/O(30)** form | reliefs (ulgi): limits, documents, PIT/O fields |
| **Ustawa o PIT** (PIT act), consolidated text Dz.U. 2026 poz. 592 | art. 3 (residency), 6 (joint / single parent), 26, 26h, 27, 27f, 45 |
| PIT-36 brochure for the same year | when PIT-37 does **not** fit |

The 2025 amounts below come from those texts. For tax year 2026, re-read the 2026 brochure and form (the field numbers will probably change).

## 1. Intake (ask, don't assume)

1. **Tax residency in 2025** (art. 3 ust. 1–1a): a resident has their centre of personal or economic interests in Poland, **or** stays more than 183 days in the tax year. Residents are taxed on **worldwide** income (art. 3 ust. 1). Moving mid-year, family abroad or two countries claiming you: **judgement call**, so stop and flag it.
2. **All income in 2025:** each PIT-11 (employer, umowa zlecenia), PIT-11A / PIT-40A (ZUS), PIT-R; labour-office benefits. Then ask about anything **without** a Polish PIT: a foreign salary, JDG (sole-trader business), foreign rent, shares, crypto, foreign interest.
3. **Marital status and dates:** married all year or during the year? Separate property (rozdzielność majątkowa)? Where does the spouse live and pay tax? What does the spouse earn, and in which country?
4. **Children:** number; age; PESEL or (if born abroad) name and date of birth; months under parental authority; where each child lives; who claims what share.
5. **Expenses for reliefs**, with documents (see §3).
6. **Last year's return:** the OPP choice, internet relief already used, IKZE, thermo-modernisation used so far.
7. Is the refund bank account in e-US still current? (Ask only yes/no. **Never** ask for the IBAN.)

## 2. Decision

**PIT-37 fits only if all of these hold** (brochure 1.1; PIT-37(31) header):
- the income is taxed on the scale (skala podatkowa) and comes **only from Polish sources**, shown in PIT-11, PIT-11A, PIT-40A, PIT-R or IFT-1R;
- no JDG or special agricultural production taxed on the scale in 2025, **even a suspended one**;
- no minors' income to add, no loss from earlier years, no tax on buildings.

| Situation | Form |
|---|---|
| Polish salary / zlecenie / ZUS benefits only | **PIT-37** |
| Foreign salary or other foreign-source scale income; income where you had to pay advances yourself | **PIT-36** + **PIT/ZG** (PIT-36 brochure, list of who files; PIT/ZG section). PIT-37's attachments are only PIT/O, PIT/D, PIT-2K and a residence certificate (brochure 1), so **there is no PIT/ZG for PIT-37** |
| JDG on the scale | **PIT-36**. JDG on the 19% flat rate: **PIT-36L** (art. 45 ust. 1a pkt 2), and the PIT-37 for the salary stays |
| Shares, ETFs, crypto, foreign interest or dividends | **PIT-38** separately (art. 45 ust. 1a pkt 1): use `pl-report-extra-income` |
| Ulga abolicyjna (abolition relief), foreign employment | PIT-36 territory: flag it for an adviser |

If PIT-36 is needed, **reject** the pre-filled PIT-37 (or let PIT-36 replace it) and **never** let it be auto-accepted. Rejecting it without filing on time risks penal-fiscal liability (brochure 1.2.2).

### How to file (poz. 9 in part B; tick one of boxes 1–4)

| Option | Conditions (all of them) | Source |
|---|---|---|
| **1 Individually** | default | brochure 6 |
| **2 Jointly with spouse** (wspólnie z małżonkiem): tax = 2 × tax on half the joint income | married **and** in community property (wspólność majątkowa) all of 2025, or from the wedding in 2025 to 31 Dec. **Both** are Polish residents (art. 3 ust. 1), **or** one is a Polish resident and the other a tax resident of another **EU/EEA state or Switzerland** (or both are), if: Polish-taxable revenue is **≥ 75%** of both spouses' total revenue; a residence certificate (certyfikat rezydencji) is held; a treaty allows information exchange; and income proof can be shown on request. Neither spouse uses the 19% flat rate (art. 30c), ryczałt (except private rent) or tonnage tax. Request in the return | art. 6 ust. 2, 3, 3a, 8, 11–13; brochure 6.1.2 |
| — spouse has **no Polish income** | still allowed (art. 6 ust. 3), as long as the spouse meets the residency rule above. **A spouse living in a non-EU/EEA country who is tax resident there does not qualify** (art. 6 ust. 2 needs art. 3 ust. 1 for both; ust. 3a covers only EU/EEA/CH). Whether a spouse living abroad is still a Polish resident (centre of vital interests) is a **judgement call** | art. 3 ust. 1a; art. 6 |
| **3 Widow/widower** | spouse died in 2025, or in 2026 before filing; married and in community property; same residency and exclusion rules as joint | art. 6a; brochure 6.2 |
| **4 Single parent** (osoba samotnie wychowująca dzieci): tax = 2 × tax on half your income | parent or legal guardian of a minor; an adult receiving zasiłek/dodatek pielęgnacyjny or renta socjalna; or an adult under 25 in school or university earning ≤ **22 546,92 zł** in 2025. You are single, divorced or widowed (or separated, or your spouse lost parental rights or is in prison). You do **not** raise any child together with the other parent, incl. alternating custody with 800+ set for both. Resident, or EU/EEA/CH resident with ≥ 75% Polish revenue and a certificate | art. 6 ust. 4c–4h, 8; brochure 6.3 |
| Box 5/6 (non-resident under art. 29 ust. 4) | EU/EEA/CH residents only, never for Polish residents | brochure 6.4 |

With an EU/EEA/CH-resident spouse (boxes 2–6), attach the **residence certificate**: count it in **poz. 156** (part M, brochure 17).

## 3. Reliefs (2025 amounts; PIT/O(30) fields; attach PIT/O, counted in poz. 155)

Documents are **not** attached. Keep them until **the end of 2031** and show them only if the office asks (PIT/O brochure 1.2). No relief for amounts already deducted, refunded, or booked as costs (PIT/O brochure 16).

| Relief | Condition | Limit 2025 | Proof to keep | PIT/O(30) → PIT-37(31) |
|---|---|---|---|---|
| **Ulga na dzieci** (child relief, art. 27f) | parental authority over a minor (or legal guardian living with the child, or foster family); also adult children on zasiłek pielęgnacyjny / renta socjalna, or under 25 and studying with ≤ 22 546,92 zł. **One child without disability:** income ≤ **112 000 zł** (married all year: both spouses together; anyone entitled to single-parent filing: own income) or ≤ **56 000 zł** (otherwise). No income limit with 2+ children or 1 child with a disability | per month: **92,67 zł** each for the 1st and 2nd child, **166,67 zł** for the 3rd, **225 zł** for the 4th and each next. Year max: 1 112,04 / 2 224,08 / 4 224,12 / 6 924,12 zł | birth certificate; guardianship / foster ruling; school certificate for adults (art. 27f ust. 5) | C: poz. 48 (number of children), 49 (single disabled child), **50/51**; E: each child's **PESEL, or name + date of birth if born abroad without PESEL**; → poz. 137/138 |
| — **extra refund** (dodatkowy zwrot) | the relief exceeds the tax | the unused part, capped at the social + health **contributions** you paid (both spouses' together if married all year), incl. contributions on income under ulga dla młodych etc. | PIT-11 poz. 95–97, 122; PIT-40A/11A poz. 53 | poz. **144–148**; total refund poz. 149 (art. 27f ust. 8–10) |
| **Internet** (art. 26 ust. 1 pkt 6a) | only in **two consecutive years**, and only if never used before (2025: first use, or first use in 2024) | **760 zł** | invoice showing who was paid and how much | B row 5: poz. 27/28 |
| **Donations** (darowizny): OPP-type non-profits (also EU/EEA ones), religious worship | bank transfer to the recipient's account; for donations in kind, a statement from the recipient. Never to private persons | together **6% of income** | transfer proof; recipient's statement | poz. 11–14, 19–20; part D: full amount and each recipient |
| **Krwiodawstwo** (honorary blood donation) | unpaid donation | 130 zł × litres; inside the 6% | certificate from the blood centre | poz. 15/16 |
| Church charity (kościelna działalność charytatywno-opiekuńcza) | receipt + report from the church entity | 100%, outside the 6% | receipt | poz. 21/22 |
| **Rehabilitation** (art. 26 ust. 1 pkt 6, ust. 7a) | the taxpayer is disabled (holds an orzeczenie or renta decision), or supports a disabled relative with income ≤ 22 546,92 zł | mostly actual cost. **2 280 zł** caps for incontinence products, guide, assistance dog, own car; medicines only above **100 zł per month** | invoices; the disability decision | poz. 23/24 |
| **IKZE** (individual retirement account) | your own payments in 2025 | **10 407,60 zł** | statement from the IKZE provider | poz. 31/32 |
| Union dues (art. 26 ust. 1 pkt 2c) | paid by you or deducted by the employer | **840 zł** | PIT-11 poz. 123 or payment proof | poz. 33/34 (Twój e-PIT pre-fills it from the PIT-11) |
| **Termomodernizacja** (thermo-modernisation, art. 26h): **yes, also in PIT-37** | owner or co-owner of a **single-family house**; items from the official list; project completed within 3 years from the end of the year of the first expense | **53 000 zł per person for all years together** (each spouse has their own); expenses from 2019–2024 can be carried in if the income was too low | **VAT invoices** from an active VAT payer | poz. 29/30 |

PIT/O part B total → poz. 42/43 → **PIT-37 poz. 128/129**. Part C total → poz. 57/58 → **poz. 137/138**. Social contributions from the PIT-11 go to **poz. 126/127**.

**Pointers only (part D, exemptions up to 85 528 zł per person, shared by all four):** ulga dla młodych (under 26, art. 21 ust. 1 pkt 148), ulga na powrót (return relief, pkt 152: tax residence moved to Poland in 2022–2025), ulga dla rodzin 4+ (pkt 153), ulga dla pracujących seniorów (pkt 154). Fields: poz. 34–41 (ticks) and 42–51 (amounts), from PIT-11 parts E/G (brochure 8). If **all** income was exempt you need not file, but you may, e.g. for the extra child refund. Such a return is **not** auto-accepted. Housing reliefs (PIT/D) and ulga abolicyjna: flag for an adviser.

**Foreigners:**
- **Children abroad:** the law asks for parental authority, not for the child to live in Poland. Give the PESEL, or the name and date of birth (art. 27f ust. 5; PIT/O part E).
- If the parents disagree on the split, 100% goes to the parent the child lives with (art. 27f ust. 4). Children living abroad with the other parent: **judgement call**.
- Foreign-language documents: a translation may be requested **(verify)**.
- **Non-residents and PIT/O reliefs:** not covered here **(verify with KIS)**.

## 4. Workflow in Twój e-PIT (15 Feb – 30 Apr)

1. **Collect** the PIT-11/11A/40A/R and relief documents into `documents/1_source_documents/07_tax/2025/`. Check each PIT-11 with `pl-check-tax-office`.
2. **Hand-off: login.** The user opens podatki.gov.pl → e-Urząd Skarbowy (by typing the address) and logs in. From **15 Feb 2026** the return is under **Twój e-PIT** (brochure 1.2.2).
3. **Read the pre-filled return.** It is **always individual**. It includes all PIT-11/11A/R/40A data, plus **child relief and the 1.5% OPP choice copied from the 2024 return**, plus union dues shown on the PIT-11.
   - Compare every PIT-11 against part E (taxpayer poz. 52–88, spouse poz. 89–125).
   - Re-check the copied child relief (children, months, shares) and the OPP.
4. **Decide:**
   - (a) **Accept** as it is;
   - (b) **edit**: filing method, reliefs, OPP;
   - (c) **reject** and file PIT-36 (§2).
   - Do **not** rely on auto-acceptance on **30 Apr 2026**: it happens only if no other scale income needs PIT-36. If tax is due, it must still be paid.
5. **Edit** in the portal's wizard. The agent may navigate and fill amounts **after** the user confirms the table:
   - poz. 9 filing method, plus the spouse's data (part C.2);
   - PIT/O reliefs, child data;
   - OPP: KRS number (poz. 151) from the official list at niw.gov.pl, amount ≤ **1.5% of poz. 141**, rounded **down to 10 gr** (poz. 152); optional purpose (153) and consent to pass on data (154).
6. **Refund account (part N, poz. 162–165):**
   - leave it empty if the account already registered (ZAP-3 / earlier) is current;
   - a new account is **typed by the user only**. It must not be a business account; for joint filing it may be the spouse's account.
7. **Summary before sending:** read the form back and show a table:
   - filing method; totals of part E: revenue, costs, income, advances (poz. 85–88; spouse 122–125);
   - deductions (126–132), base (133), tax (134), reliefs (137/138);
   - **tax due (poz. 141)**, **to pay (142)** or **refund (143)**, extra child refund (148), total refund (149);
   - OPP (151–152), attachments (155–158).
   Also add the assumptions and judgement calls.
8. **Hand-off: submit.**
   - The user ticks any declarations and presses **"Akceptuj i wyślij"**. The return is then sealed by the Szef KAS, and no personal signature is needed.
   - With joint filing, sending it alone also states, under penal liability, that the spouse authorised the joint request (art. 6 ust. 2a).
   - Outside Twój e-PIT (e-Deklaracje): a qualified signature, or authorisation data that need the **2024** return.
9. **Pay** any poz. 142 amount **by 30 Apr 2026** (art. 45 ust. 4 pkt 1) to the user's **mikrorachunek podatkowy** (individual tax micro-account, from the generator on podatki.gov.pl). **The user pays.**
10. Leaving Poland as a non-resident before 15 Feb: file **before leaving** (brochure 2).

## 5. After filing

- **UPO** (urzędowe poświadczenie odbioru, official receipt) is the proof of filing. Download it plus the PDF of the return into `documents/2_submissions/NN_US_PIT-37_2025_<date>/proofs/` and `sent/`. Twój e-PIT shows it at once under "Złożone dokumenty".
- **Refund timing** (art. 77 Ordynacja; brochure 13.3):
  - **45 days** from an electronic return, 3 months from a paper one;
  - after a korekta, counted from the korekta.
  - Arrears are offset first. Without an account on file, the refund comes by postal order, minus costs.
- **OPP 1.5%** is transferred only if the return is filed by 30 Apr (or corrected by **1 Jun 2026**) and the tax is paid by **30 Jun 2026** (brochure 16).
- **Korekta** (correction, art. 81 Ordynacja): file the same way (Twój e-PIT, e-form or paper):
  - poz. 7 box 2, poz. 8 box 1;
  - no justification needed;
  - possible until the **end of 2031** for 2025 (brochure 5.2).
  - Found income that needs PIT-36 after filing PIT-37? How to switch forms: ask KIS **(verify)**.
- Calendar: remind on 2027-02-15 (next season) and when the refund is due.

## 6. Output

- `documents/3_ready_packages/PIT-37_2025_summary.md`: table field → amount → source document, the filing method and why, reliefs with their proof files, the OPP, the expected refund or payment with its due date, and open **(verify)** items. Footer: "Rules as of 2026-12-07".
- A case-log entry: date, brochure and form variant used, decisions, UPO reference.

## 7. Hard rules

- The **user** logs in, ticks declarations, presses "Akceptuj i wyślij", pays, and types any IBAN. The agent never types or stores an account number, password or code.
- Never submit without the full summary (§4 step 7) and a clear "yes".
- Never use PIT-37 when §2 points to PIT-36. Never let a wrong pre-filled return auto-accept.
- Joint or single-parent filing only when **every** condition in §2 is confirmed. If in doubt, file individually and flag it.
- Field numbers only from that year's form variant. Amounts only from that year's brochure or the act.
- No personal data of the user in this skills repo. Examples are invented ("Example Sp. z o.o.").
