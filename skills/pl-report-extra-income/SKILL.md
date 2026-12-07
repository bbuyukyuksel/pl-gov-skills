---
name: pl-report-extra-income
description: Help a Polish tax resident (incl. foreigners) report income outside their PIT-11 - capital gains from foreign or app brokers without PIT-8C (Revolut, Trading 212, Interactive Brokers, eToro...), ETFs, CFD/forex, crypto, foreign dividends and foreign interest (e.g. savings accounts at non-Polish banks) - in PIT-38 (sections C/D, E/F, G), with NBP conversion (art. 11a), FIFO, foreign tax credit, loss and crypto-cost carry-forward, and PIT/ZG only where it applies. Works from the official MF brochure and the PIT act like a careful Polish tax adviser, builds a reproducible calculation, and leaves filing to the user. Use on "PIT-38", "Revolut tax", "do I have to declare my stocks / ETF / crypto / savings interest", "podatek Belki", "foreign dividends", "W-8BEN", "extra income tax Poland".
metadata:
  version: "1.1.0"
  last-verified: "2026-12-07"
  valid-for-tax-year: "2025"
  review-after: "2027-02-15"
  sources: "pit38-brochure-2025,pit38-form-18,pit36-brochure-2025,pit-act,pit38-brochure-2026,podatki-pit-forms"
---

# Extra income: PIT-38 and friends

> **Verified 2026-12-07** · review after 2027-02-15 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` and `pl-check-tax-office` first. This skill is the calculation and reporting part for income **not** covered by an employer's PIT-11.

> **Not tax advice.** The agent works like a careful Polish tax adviser (doradca podatkowy): it cites the law, shows every number and marks every judgement call. Anything marked **(verify)** or "judgement call" goes to the user, and if the money matters, to KIS (22 330 03 30) or a licensed doradca podatkowy. The user signs and sends the return.

## 0. Sources of truth (re-read every season)

| Source | Use |
|---|---|
| **MF "Broszura informacyjna do zeznania PIT-38" for the tax year** (podatki.gov.pl → PIT → Formularze; e.g. `broszura-do-pit-38-za-2025-r.pdf`) | section-by-section rules, field numbers ("poz.") |
| **PIT-38 form** of the tax year (variant changes, e.g. PIT-38(18) for 2025) | **field numbers change between variants: never hard-code them, read them from that year's form** |
| **Ustawa o PIT**, current consolidated text (tekst jednolity) on isap.sejm.gov.pl / eli.gov.pl | art. 3 (residency), 11a (FX), 17 ust. 1f (crypto disposal), 22 ust. 14–16 (crypto costs), 24 ust. 10 (FIFO), 30a (flat 19% on interest/dividends; ust. 9 foreign tax credit), 30b (capital gains; ust. 5a–5b credit), 45 ust. 1a (separate return), 9 ust. 3 (losses) |
| **The relevant double-tax treaty** (podatki.gov.pl → "Umowy o unikaniu podwójnego opodatkowania") | withholding rates on dividends/interest |
| NBP table A average rates: `api.nbp.pl` | FX conversion (see `scripts/nbp_rate.py`) |

The rules below were checked on 2026-12-07 against the **2025 brochure**, the **published PIT-38(18) form** and the **consolidated PIT act Dz.U. 2026 poz. 592 with its amendments up to poz. 1609** (watched via ELI, manifest id `pit-act`). The MF brochure **for 2026** (`broszura-do-pit-38-za-2026-r`) has the same rules and field numbers, and also lets **losses from fund units of 2024–2025** be deducted. Re-check everything for the year you are filing.

**Coming for tax year 2027** (in force 1 January 2027; returns filed in 2028), don't apply to 2025 or 2026:
- art. 30a ust. 1 pkt 3 (Dz.U. 2026 poz. 1585): the 19% flat tax covers "interest **or other revenue**" from money kept in bank accounts or other forms of saving or investing, including statutory valorisation. Savings products paying something other than "interest" are then explicitly in scope.
- **OKI** (osobiste konta inwestycyjne, Dz.U. 2026 poz. 1098): revenue from assets held in an OKI is outside the PIT act. Don't report it in PIT-38.

## 1. Intake (ask, don't assume)

1. **Tax residency in the tax year** (art. 3 ust. 1a): centre of vital interests in Poland **or** more than 183 days in Poland. Residents are taxed on **worldwide** income, so foreign accounts count. Mixed or unclear residency (moved mid-year, family abroad) is a judgement call: stop and flag it.
2. **List every account and platform** active in the year: brokers, investment apps, crypto exchanges or wallets, foreign bank or savings accounts, P2P lending. For each: provider, legal entity and country, account currency.
3. **For each, what happened in the year:** sales / closures, dividends or distributions, interest, fees, crypto buys and sells, transfers between platforms.
4. **What Polish documents exist:** a **PIT-8C** (from Polish brokers, usually by the end of February), or Polish tax already withheld ("podatek pobrany", "19% PL") on interest/dividends. Foreign platforms normally issue **no PIT-8C** and withhold **no Polish tax**. Confirm on the actual statement, don't assume.
5. **Spouses:** PIT-38 is always **individual**. Capital income is not added to the scale income (art. 30b ust. 5) and joint filing (art. 6 ust. 2) concerns scale income. A joint account held under marital property: how the income splits between spouses is a judgement call, so ask (verify).

## 2. What goes where

| Income | Form / section (2025 layout) | Rate and notes |
|---|---|---|
| Sale of shares, ETFs, bonds and fund units; derivatives incl. **CFD/forex**; options (art. 30b ust. 1) | **PIT-38 section C** (row 1 = PIT-8C data; **row 2 = foreign or no-PIT-8C income**), tax in **section D** | 19% of the income. Revenue and costs from all brokers are added together, so a loss at one broker offsets gains at another in the same year |
| **Crypto (waluty wirtualne)** sold for fiat, goods, services or rights (art. 30b ust. 1a) | **PIT-38 section E**, tax in **F** | 19%. Kept **separate** from section C (no netting between them) |
| **Foreign interest** (bank or savings accounts, "Savings Vaults", money-market style accounts), **foreign dividends**, bond coupons, fund distributions, where **no Polish payer** withheld tax (art. 30a ust. 1 pkt 1–5) | **PIT-38 section G**: the 19% flat tax on the gross amount (2025: poz. 47), minus foreign tax (art. 30a ust. 9; 2025: poz. 48) = difference (2025: poz. 49) | 19% of the **gross** amount, with no costs deductible. The law (art. 30a ust. 11) lets these be shown in the art. 45 ust. 1 return **or** PIT-38. In practice that means PIT-36, whose 2025 brochure has fields for it; **don't assume PIT-37 has them, check that year's form**. Show them **once**; PIT-38 section G is the usual place |
| Polish bank interest, Polish dividends with tax already withheld by a Polish płatnik | nothing to declare (final tax) | check the statement shows the 19% deduction |
| Polish dividends where the Polish payer withheld per art. 30a ust. 2a (omnibus accounts) | PIT-38 informational position (2025: poz. 65) | read the brochure |
| Foreign **employment, business or rental** income, Polish civil contracts | **not this skill**: PIT-36/37 (+ PIT/ZG, exemption or credit method per treaty), PIT-28 for private rent | use `pl-check-tax-office` and the PIT-36 brochure; flag for an adviser |

**PIT/ZG is attached to PIT-38 only** for foreign capital gains or crypto income (art. 30b ust. 5a–5b, 5e–5f) **where tax was actually paid abroad** and is credited, one PIT/ZG per country (2025 brochure, part L). **No PIT/ZG for section G** (dividends or interest). Whether to attach PIT/ZG for foreign-source gains with **zero** foreign tax is a judgement call: the brochure ties PIT/ZG to the credit method, but many advisers attach it with 0 for each country. It is harmless either way; tell the user and let them choose.

**Filing obligation (art. 45 ust. 1a), deadline 15 February to 30 April:**
- **Any** sale or redemption in section C, **even at a loss**, means filing PIT-38. A loss is needed later to deduct it.
- Crypto: section E is filled **also when there were only purchases (costs) and no sale**, so the costs carry forward (brochure part E, points 2–3). Don't skip the year.
- Only untaxed foreign interest or dividends: they must be declared and paid, normally in PIT-38 section G.
- **Twój e-PIT pre-fills PIT-38 only from PIT-8C data.** Automatic acceptance on 30 April covers **only** PIT-8C income. With any other income the user **must file their own (corrected) PIT-38**; the brochure warns of penal-fiscal liability otherwise.

## 3. Calculation rules

**Currency (art. 11a):** every foreign amount (revenue, cost, fee, foreign tax) is converted at the **NBP table A average rate from the last business day BEFORE** the day of that event. Each leg uses its own date: a buy in 2023 uses the 2023 rate, the sale uses the sale-date rate. Never use the broker's FX rate or a yearly average. Use `scripts/nbp_rate.py` (single date or a CSV batch).

**Day of income (securities):** the brochure says revenue arises when **ownership passes to the buyer**. For exchange trades this is the **settlement date** (T+1/T+2), and some brokers report only the trade date.
- Practice differs, so it is a judgement call.
- Recommended: use settlement dates where the statement shows them, apply one method consistently and note it in the log.
- Year-end trades can fall into the next tax year.

**Cost basis:**
- Cost is the purchase price plus related fees (commissions, FX or transfer fees tied to the trade) (brochure part C).
- **FIFO** applies to securities bought at different prices, **separately for each securities account** (art. 24 ust. 10).
- Fractional shares, stock splits, spin-offs and corporate actions: rebuild the cost per lot and flag anything unusual.

**Derivatives / CFD / forex:**
- The income is the realised result per closed position.
- Swap and rollover, overnight fees and commissions belong to it.
- Brokers' "realised P&L" reports are a start, but the PLN conversion must still follow art. 11a per leg, or per realised result if the platform only settles results (judgement call; document it).

**Crypto (art. 17 ust. 1f, art. 22 ust. 14–16):**
- Taxable disposal means crypto → fiat, goods, services or a property right. **Crypto → crypto is not a disposal** and is tax-neutral.
- Costs are the documented purchase expenses plus disposal costs, including fees paid to exchanges or VASPs. Pooling is used, **not FIFO**: all the year's crypto costs go against all the year's crypto revenue.
- Costs above revenue are **carried forward to the next year with no time limit and no 50% cap** (art. 22 ust. 16; carried-over amount: 2025 poz. 38 → 40). This is not a "loss" under art. 9 ust. 3.
- Unclear cases are judgement calls, flag them: staking or lending rewards, airdrops, mining, stablecoins or e-money tokens, NFTs, DeFi, card cashback in crypto.

**Losses from section C (art. 9 ust. 3):** deductible in the **next 5 years**, either at most **50% of that loss per year**, or once up to **5,000,000 zł** with the rest under the 50% rule. Only from the same source (section C), never against crypto or salary.

**Foreign tax credit:**
- **Section G (dividends/interest), art. 30a ust. 9:** the foreign tax paid is deducted, **at most 19%** of that income.
  - Creditable is only tax **legitimately due under the treaty**. Example: US dividends with a valid W-8BEN at 15% leave 4% to pay in Poland.
  - Excess withholding (e.g. 30% without W-8BEN, or a source country's domestic rate above the treaty rate) is generally **reclaimed from the foreign tax office**, not credited in Poland (verify for the country).
  - Keep the broker's withholding records.
- **Section C/E gains, art. 30b ust. 5a–5b / 5e–5f:** credit limited to the part of the Polish tax that proportionally falls on the foreign income. Only here is PIT/ZG needed.

**Rounding:**
- Tax bases (poz. "podstawa") and the tax due: round to whole złoty (under 50 gr down, 50 gr and above up).
- Section G flat tax on **interest** (art. 30a ust. 1 pkt 1–3) is rounded **up to the full grosz** (art. 63 § 1a Ordynacja podatkowa). Dividends (pkt 4) are rounded to whole złoty (brochure part G).
- Read the year's brochure for each field.

**Payment:** to the user's individual tax micro-account (mikrorachunek podatkowy, generated on podatki.gov.pl), by 30 April. **The user makes the payment.**

## 4. Workflow

1. **Collect** (the user downloads; the agent never logs into brokers or banks with the user's credentials): for each platform, the yearly **transaction / account statement**, **realised P&L or "tax report"**, **dividend and interest report with withholding**, and for crypto the full trade history (CSV) incl. fees.
   - Save under `documents/1_source_documents/07_tax/<year>/<platform>/`.
   - App platforms usually offer these under statements or documents. Names change, so ask the user to export a **full-year** statement and an "account statement / P&L / tax" document. Check the date range.
2. **Classify** every line into: C (securities and derivatives), E (crypto), G (interest and dividends), "not this skill", or "unclear".
3. **Convert** with NBP rates (`scripts/nbp_rate.py --csv`). Keep the rate date per line.
4. **Compute** in a reproducible sheet or CSV, `documents/3_ready_packages/PIT-38_<year>_calc.csv` (or .xlsx): lots with FIFO, per-platform subtotals, section totals, foreign tax per country, losses or costs carried in from earlier years (from the previous PIT-38).
5. **Cross-check:**
   - platform totals against the sheet (differences come from FX and dates, so explain them),
   - PIT-8C (if any) against the sheet,
   - the previous year's PIT-38 carry-forwards,
   - the foreign tax limit per country.
6. **Summary for the user** (in their language), before anything is filed:
   - the table of amounts per field of **that year's** form,
   - the assumptions and judgement calls,
   - documents the user must keep: **5 years from the end of the year in which the payment deadline passed** (statute of limitations, art. 70 Ordynacja; verify).
7. **Filing:** the user files in e-Urząd Skarbowy → Twój e-PIT (edit the pre-filled PIT-38 or reject it and file their own) or via e-Deklaracje.
   - The agent can guide screen by screen. **The user enters the final values, signs, sends and pays.**
   - Download the **UPO** to `documents/2_submissions/NN_PIT-38_<year>/proofs/`.
8. **Late or wrong?** A correction (korekta) can be filed under art. 81 Ordynacja. If a past year was missed:
   - file the late return and pay the tax with interest,
   - consider **czynny żal** (voluntary disclosure, art. 16 KKS) *before* the office finds out.
   - Flag this to a doradca podatkowy; don't improvise.

## 5. Platform notes (verify every year on the statement itself)

- **Foreign broker and investment apps** (EU-licensed apps, US brokers, etc.): generally **no PIT-8C and no Polish tax withheld**, so everything goes to section C row 2 and section G. Dividends on US shares usually come net of US withholding (15% with W-8BEN).
- **Savings or interest products at a non-Polish bank** (incl. app banks licensed in another EU state): if the statement shows **no Polish 19% deduction**, the gross interest goes to section G, converted at the NBP rate **per credit date**. Daily-accruing products mean many small lines; batch them with the script.
  - If a provider starts acting as a **Polish płatnik** (e.g. through a Polish branch), it will show Polish tax withheld; then there is nothing to declare for those amounts.
  - **Check the statement; don't rely on blogs.**
- **Crypto exchanges:** fiat in and out, plus purchases and sales, from the exchange CSV. Internal crypto → crypto swaps are neutral. Card spending in crypto **is** a disposal.
- **Polish brokers:** PIT-8C covers that account only. Add foreign accounts yourself.

## 6. Output

- `PIT-38_<year>_calc.csv/xlsx` (reproducible), `PIT-38_<year>_summary.md` (field → amount → source line), and any PIT/ZG data per country.
- Open questions marked **(verify)**, with the exact question to ask KIS or an adviser.
- A case-log entry with the date, sources read (brochure version, act consolidated text) and decisions.

**Hard rules:** no filing, payment or bank-account change by the agent. No guessing a field number from memory. No mixing section C and crypto. No double-reporting section G income in both PIT-36 and PIT-38.
