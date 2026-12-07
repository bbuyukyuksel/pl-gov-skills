---
name: pl-start-business
description: Help an individual (incl. foreigners) set up and run a Polish sole proprietorship (jednoosobowa działalność gospodarcza, JDG), typical for B2B IT contractors - checks whether the person's residence title allows a JDG on the same terms as Poles (art. 4 of the foreign entrepreneurs act), walks through CEIDG registration on biznes.gov.pl (PKD 2025 codes, start date, tax form, ZUS, VAT-R, bank account), compares tax forms (skala, liniowy 19%, ryczałt incl. 12% IT rate) and their deadlines, explains ZUS stages for new businesses (ulga na start, preferencyjne składki, Mały ZUS Plus) and 2026 health contribution, VAT exemption limit, VAT-UE / reverse charge for EU clients, KSeF e-invoicing, bookkeeping, suspension and closure. Leaves the tax-form choice to an accountant. Use on "JDG", "działalność gospodarcza", "CEIDG", "B2B contract", "self-employed in Poland", "ryczałt IT", "ulga na start", "mały ZUS", "VAT zwolnienie", "KSeF", "open a company in Poland as a freelancer".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  valid-for-tax-year: "2026"
  review-after: "2027-01-31"
  sources: "entrepreneurs-act,foreign-entrepreneurs-act,pit-act,lump-sum-tax-act,social-insurance-act,health-care-act,vat-act,biznes-ceidg-register,biznes-pkd,biznes-address,biznes-zus-registration,zus-rates-2026,ksef-portal"
---

# Starting a sole proprietorship (JDG)

> **Verified 2026-12-07** · review after 2027-01-31 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first. Login and signing (login.gov.pl, Profil Zaufany, podpis osobisty): `pl-digital-identity`. Contribution history after registration: `pl-check-zus`. Residence-permit questions: `pl-residence-permit`; job loss on a permit: `pl-notify-job-change`.

> **Not tax advice.** Rates and deadlines below are from the acts; *which* tax form and ZUS option pays off is a judgement call. Recommend a **biuro rachunkowe** (accounting office) or **doradca podatkowy** (licensed tax adviser) before the choice. The user signs and sends everything. Many 2026 amounts change on 1 January: past `review-after`, re-check §4–§6.

## 0. Sources (checked 2026-12-07)

| Topic | Source |
|---|---|
| Who may run a JDG | Ustawa o zasadach uczestnictwa przedsiębiorców zagranicznych… art. 4 (t.j. Dz.U. 2026 poz. 1313) |
| Start date, ulga na start, suspension, unregistered activity | Prawo przedsiębiorców art. 5, 17, 18, 22–25 (t.j. Dz.U. 2026 poz. 1484) |
| Skala / liniowy | Ustawa o PIT art. 9a, 27, 30c, 44, 45 (t.j. Dz.U. 2026 poz. 592) |
| Ryczałt | Ustawa o zryczałtowanym podatku dochodowym art. 6, 8, 9, 11, 12, 21 (t.j. Dz.U. 2025 poz. 843, amended Dz.U. 2026 poz. 779 – not rates) |
| ZUS | Ustawa o systemie ubezpieczeń społecznych art. 18a, 18aa, 18c, 36, 47 (t.j. Dz.U. 2026 poz. 1474); 2026 amounts: zus.pl "Wysokość składek na ubezpieczenia społeczne" |
| Health contribution | Ustawa o świadczeniach opieki zdrowotnej… art. 79, 79a, 81 (t.j. Dz.U. 2025 poz. 1461) + zus.pl 2026 amounts |
| VAT, KSeF | Ustawa o VAT art. 28b, 96, 97, 99, 106ga, 113, 145m (t.j. Dz.U. 2026 poz. 1263, amended Dz.U. 2026 poz. 1446) |
| CEIDG procedure | biznes.gov.pl/pl/portal/ou736 (CEIDG registration), 00119 (PKD), 00118 (address), 00275 (ZUS) |

Quotes per claim: `sources/verification/pl-start-business.md` (repo).

## 1. Intake (ask, don't assume)

1. **Citizenship**; EU/EEA/Swiss or not.
2. **Residence title** (non-EU): card type and the **legal basis printed on the decision** ("art. … ustawy o cudzoziemcach"), validity, and whether a new application is pending (stempel). Blue Card = art. 127.
3. **PESEL**: required for a foreigner filing the CEIDG application since 1 Nov 2026 (or an EU cross-border eID identifier).
4. **Current/past employment**: will any B2B client be the **current or a former employer** (this year or last) for the same kind of work? This removes ulga na start, preferential ZUS, ryczałt and liniowy (§4–§5).
5. **Any business in the last 60 months** (registered, suspended or closed) – decides ulga na start / preferential ZUS.
6. **Work**: what exactly (software development, consulting, admin…), clients' countries, B2B or private clients, expected monthly revenue and costs, planned start date, first invoice date.
7. **Profil Zaufany / podpis osobisty** for login and signature (`pl-digital-identity`), a Polish address for CEIDG, e-Doręczenia wish.
8. **Accountant** chosen? If yes, they usually prepare the tax/VAT parts.

## 2. Can this person run a JDG?

| Person | JDG on the same terms as Poles? | Basis |
|---|---|---|
| EU/EEA citizen (and family members joining them) | Yes | art. 4 ust. 1, ust. 2 pkt 4 |
| Non-EU with: permanent residence (pobyt stały), EU long-term resident, refugee / subsidiary protection, humanitarian / tolerated stay, temporary protection, Karta Polaka | Yes | art. 4 ust. 2 pkt 1 lit. a, b, d–f, pkt 2, 3 |
| Non-EU with temporary residence granted under **art. 127 (Blue Card)**, 137a, 144, 151 ust. 1, 159 ust. 1 or 186 ust. 1 pkt 3, 4, 7 of the act on foreigners | Yes | art. 4 ust. 2 pkt 1 lit. c |
| Temporary residence + marriage to a Polish citizen living in Poland | Yes | art. 4 ust. 2 pkt 1 lit. g |
| Temporary residence for business, to continue an existing CEIDG business | Yes | art. 4 ust. 2 pkt 1 lit. h |
| Staying on art. 108 ust. 1 pkt 2 (pending application) after one of lit. c or g | Yes | art. 4 ust. 2 pkt 5 |
| Any **other** foreigner, e.g. temporary residence and work (zezwolenie na pobyt czasowy i pracę, art. 114), visa, visa-free | **No JDG**: only sp. z o.o., S.A., P.S.A., sp.k., S.K.A. (unless a treaty says otherwise) | art. 4 ust. 3 |

**Blue Card holders:** art. 4 allows the JDG, but the **permit itself** stays tied to the highly-qualified employment it was granted for. Running B2B *instead of* that job can put the permit at risk. The registration doesn't settle this: stop and check `pl-residence-permit` / the voivode office before the user quits the job or switches to B2B. (verify)

Foreigners outside art. 4 ust. 1–2 can't use the "działalność nierejestrowana" small-activity rule either (Prawo przedsiębiorców art. 5 ust. 7).

## 3. CEIDG registration step by step

Free of charge; online only (biznes.gov.pl, mObywatel, or selected banks/accounting firms). Through a bank you register **only** the business; ZUS and VAT then go separately. No proxy (pełnomocnik) for the online application.

| # | Step | Who |
|---|---|---|
| 1 | Prepare data: identity document (passport/ID), PESEL, all citizenships, home address, **business name containing first and last name**, PKD codes, start date, tax office, email, e-Doręczenia choice | Claude collects, user confirms |
| 2 | **PKD 2025** codes (5-character subclass, e.g. `62.10.B`): one main (przeważający) + additional. New businesses use PKD 2025 only. Note: the **ryczałt rate depends on the PKWiU of the service**, not the PKD code | Claude proposes from the GUS key, user decides with accountant |
| 3 | **Addresses**: delivery address (adres do doręczeń) is mandatory; a fixed place of business only if there is one ("brak stałego miejsca wykonywania działalności gospodarczej" is allowed). Legal title needed for any address entered (e.g. owner's consent in a rented flat) | User |
| 4 | Open biznes.gov.pl, service "Zarejestruj działalność gospodarczą", log in with login.gov.pl | **Hand-off**: user logs in |
| 5 | Fill the CEIDG-1 wizard (Claude may fill fields per `pl-gov-basics` §5). Start date = the day of filing or later | Claude fills, user checks |
| 6 | Optional parts after "Chcę kontynuować": **tax form statement** (skala/liniowy/ryczałt), **ZUS** registration (ZUA = social + health; ZZA = health only, e.g. during ulga na start), **VAT-R** (only once a NIP exists; first-time registrants often file VAT-R separately after the NIP is assigned), **business bank account** (must be reported; later changes too) | User decides each; Claude explains |
| 7 | Read back the whole form (`get_page_text`), show a table, then **user signs** (Profil Zaufany, qualified or personal signature) | **Hand-off** |
| 8 | Entry appears **no later than the next working day**; CEIDG passes data to the tax office (NIP), GUS (REGON) and ZUS. Business may start on the filing day | Check CEIDG search |
| 9 | If ZUS wasn't done in the wizard: report to ZUS **within 7 days** of the start date (ZUA or ZZA, with occupation code). Create/verify the eZUS (PUE) account | User, `pl-check-zus` |
| 10 | If e-Doręczenia was chosen: activate the mailbox after the address is created (`pl-check-box`) | User |
| 11 | Changes to CEIDG data (address, PKD scope): update **within 7 days** | User |

File the signed application and UPO in `2_submissions/NN_CEIDG_rejestracja_<date>/`.

## 4. Tax forms (PIT) – comparison

| | Skala (general rules) | Podatek liniowy | Ryczałt od przychodów ewidencjonowanych |
|---|---|---|---|
| Rate | 12% up to 120 000 zł, then 10 800 zł + 32% above (art. 27 ust. 1); tax-reducing amount 3 600 zł | 19% of income (art. 30c ust. 1) | % of **revenue**, no costs. IT (PKWiU 62.01.1 ex, 62.01.2, 62.02 ex, 62.02.10.0, 62.03.1, 62.09.20.0 ex; software packages 58.29): **12%** (art. 12 ust. 1 pkt 2b); data processing 63.11.1 ex: 15%; other services default 8.5% (pkt 5 lit. a) – PKWiU must be checked per service |
| Costs deductible | Yes | Yes | No |
| Health contribution | 9% of income, min. on minimum wage (§5) | 4.9% of income, min. 9% of minimum wage (§5); paid contribution deductible up to a yearly limit (art. 30c ust. 2 pkt 2: 8 700 zł base, indexed; 2026 amount: verify) | 9% of a fixed base by revenue bracket (§5); 50% of paid health contribution deductible from revenue (art. 11 ust. 1a) |
| Joint filing with spouse | Yes | No | No (verify with accountant) |
| Former/current employer as client (same work as this or last year) | Allowed | Lose liniowy for the year (art. 9a ust. 3) | Lose ryczałt for the year (art. 8 ust. 2) |
| **How / deadline to choose** | Default if nothing chosen | Written statement to the tax office (or in CEIDG) **by the 20th of the month after the month of the first revenue** in the year; December revenue → by year end (art. 9a ust. 2) | Same deadline (ryczałt art. 9 ust. 1); not chosen in time → general rules (art. 9 ust. 3) |
| Advance payments | Monthly by the 20th of the next month (art. 44) | Same | Monthly by the 20th; quarterly option for new businesses (art. 21 ust. 1, 1a–1b); December by 20 January |
| Annual return | PIT-36, 15 Feb – 30 Apr (art. 45 ust. 1) | PIT-36L, same | PIT-28, 15 Feb – 30 Apr (art. 21 ust. 2 pkt 2) |
| Records | KPiR (księga przychodów i rozchodów) | KPiR | Ewidencja przychodów |

The choice **carries over to next years** unless changed by the same deadline (art. 9a ust. 2b; ryczałt art. 9 ust. 1b). Electronic records sent as JPK: the acts now require computer-kept books/records sent electronically (PIT art. 24a; ryczałt art. 15 ust. 12); the start date for individuals: (verify).

## 5. ZUS stages for a new business (2026 amounts)

| Stage | When | Social contributions (base / 2026 amount) | Conditions | Basis |
|---|---|---|---|---|
| **Ulga na start** | First **6 months** from start | None (health only: ZZA) | First business ever or ≥60 months since last suspension/closure; **not** for a current/former employer (this or last year, same work) | Prawo przedsiębiorców art. 18 |
| **Preferencyjne składki** ("mały ZUS") | Next **24 calendar months** | Base ≥30% of minimum wage = **1 441,80 zł**; 456,18 zł with voluntary sickness, 420,86 zł without (no FP/FS) | Same 60-month and former-employer conditions | SUS art. 18a, 18aa |
| **Mały ZUS Plus** | After the above, if eligible | Base = 0.5 × prior-year average monthly income; between 30% of minimum wage and 60% of forecast average wage | Prior-year revenue ≤ **120 000 zł** (pro-rata if partial year), business ≥60 days last year; max **36 months in each 60** | SUS art. 18c |
| **Full ZUS** | Otherwise | Base ≥60% of forecast average wage = **5 652 zł**; 1 926,76 zł with sickness, 1 788,29 zł without (incl. FP/FS) | – | SUS art. 18 ust. 8 |

- Sickness insurance (chorobowe) is **voluntary** for a JDG: no sick pay without it.
- ZUS payment and declaration: by the **20th of the next month** (SUS art. 47 ust. 1 pkt 4).
- Wypadkowe rate 1.67% assumed by ZUS; minimum wage 2026 = 4 806 zł; forecast average wage 2026 = 9 420 zł (zus.pl).

**Health contribution 2026** (contribution year 1 Feb 2026 – 31 Jan 2027; also during ulga na start):

| Tax form | Rule | Minimum / amounts 2026 |
|---|---|---|
| Skala | 9% of previous month's business income (art. 79, 81 ust. 2c) | base ≥ minimum wage 4 806 zł → min. **432,54 zł** (Jan 2026: 314,96 zł) |
| Liniowy | 4.9% of previous month's income (art. 79a) | min. 9% of minimum wage = **432,54 zł** |
| Ryczałt | 9% of a fixed base by revenue since 1 Jan (art. 81 ust. 2f; GUS Q4 2025 average wage 9 228,64 zł) | ≤60 000 zł: **498,35 zł** · 60 000–300 000 zł: **830,58 zł** · >300 000 zł: **1 495,04 zł** |

Annual health reconciliation for skala/liniowy/ryczałt happens in the following spring's ZUS declaration (verify date with ZUS/accountant).

## 6. VAT and invoices

| Topic | Rule |
|---|---|
| **Subjective exemption** (zwolnienie podmiotowe) | Sales ≤ **240 000 zł** (from 1 Jan 2026) in the previous and current year; starting mid-year: limit pro rata (art. 113 ust. 1, 9). Lost from the sale that crosses it (ust. 5, 10) |
| **No exemption** for e.g. legal services and **advisory services (doradztwo)** (art. 113 ust. 13 pkt 2). IT **consulting** may fall here – ask an accountant/KIS before relying on the exemption (verify) |
| Voluntary VAT | Allowed; notify before the month (or before the first sale) (art. 113 ust. 4). Back to exemption only after a full year (ust. 11) |
| **VAT-R** | Before the first taxable activity (art. 96 ust. 1); needs a NIP. VAT return JPK_V7M by the **25th** of the next month (art. 99 ust. 1) |
| **Services to EU business clients** | Place of supply = client's country (art. 28b) → invoice without Polish VAT, "odwrotne obciążenie" (reverse charge). **Even a VAT-exempt** JDG must register as **VAT-UE** before the first such service (art. 97 ust. 3 pkt 2) and file the summary report VAT-UE (verify frequency/form with accountant) |
| Clients outside the EU | Usually also art. 28b (outside Polish VAT); check per contract (verify) |
| **KSeF** (e-invoices) | Structured invoices via KSeF are mandatory for taxpayers (art. 106ga ust. 1), not for invoices to private persons (ust. 2 pkt 4). Transitional: until **31 Dec 2026** a taxpayer whose monthly invoiced sales incl. VAT are ≤ **10 000 zł** may still use paper/PDF (art. 145m). From **1 Jan 2027**: KSeF for all B2B invoices. Applies to VAT-exempt taxpayers too, and invoices to foreign buyers (verify on ksef.podatki.gov.pl "JDG i MŚP") |
| B2B payments | Over **15 000 zł** per transaction with another business: through the business payment account (Prawo przedsiębiorców art. 19) |

## 7. Ongoing duties calendar

| When | What |
|---|---|
| Within 7 days of start | ZUS registration if not done in CEIDG |
| By the 20th of the month after first revenue | Liniowy / ryczałt statement (if not in CEIDG) |
| Monthly, 20th | ZUS DRA + contributions; PIT advance or ryczałt (ryczałt quarterly option) |
| Monthly, 25th | JPK_V7M (VAT payers) |
| Each invoice | KSeF (subject to §6 transition) |
| 15 Feb – 30 Apr | PIT-36 / PIT-36L / PIT-28 |
| Spring | Annual health contribution reconciliation (verify date) |
| Within 7 days of a change | Update CEIDG (address, PKD scope, bank account) |
| Before ulga na start / preferential period ends | Change ZUS registration code (ZUA) – ask accountant or ZUS |

**Suspension (zawieszenie)**: a JDG without employees may suspend for an indefinite or fixed period of **at least 30 days** (Prawo przedsiębiorców art. 22–23); no current revenue while suspended (art. 25). **Closure**: CEIDG application to end the business (wykreślenie) on biznes.gov.pl; then ZUS deregistration, final VAT/PIT matters with the accountant (verify steps on biznes.gov.pl).

## 8. Output

A summary in the user's language, saved as `documents/3_ready_packages/JDG_plan_<date>.md`:
- **Eligibility**: residence title → art. 4 basis, or "no JDG, consider sp. z o.o.", plus the Blue Card warning if relevant.
- **CEIDG data sheet**: name, PKD 2025 codes, start date, addresses, ZUS option, VAT status, e-Doręczenia – ready to type.
- **Tax-form comparison** for the user's numbers (example: invented client "Example Sp. z o.o.", 20 000 zł/month revenue) with every assumption shown, marked "for discussion with an accountant".
- **ZUS timeline**: month-by-month stage (ulga na start → preferential → Mały ZUS Plus / full) with 2026 amounts.
- **Deadlines** for the next 3 months, (verify) items, and the footer "Rules as of <date>".

Update the case log.

## 9. Hard rules

- Never choose the tax form, ZUS option or VAT status for the user; show the trade-offs and the deadline, recommend an accountant.
- Never sign, log in, type IBANs or tick declarations (`pl-gov-basics` §1).
- Never tell a Blue Card / work-permit holder that a JDG is "fine" for their residence status; route to `pl-residence-permit`.
- Amounts are **2026**; past 31 Jan 2027 or for another year, re-check zus.pl and the acts first.
- Only official sources: biznes.gov.pl, zus.pl, podatki.gov.pl, ksef.podatki.gov.pl, api.sejm.gov.pl / isap.sejm.gov.pl. Help lines: KIS 22 330 03 30, ZUS COT 22 560 16 00, biznes.gov.pl contact centre.
