---
name: pl-check-tax-office
description: Check a foreigner's Polish tax situation in e-Urząd Skarbowy (podatki.gov.pl) - which urząd skarbowy is competent, tax residency, PIT-11 forms from employers and a field-by-field PIT-11 error check, Twój e-PIT / PIT-37 status and deadlines, refunds or arrears, messages/decisions in the e-US inbox, and data to update after a move or job change. Use on "check my PIT-11", "is my PIT-11 correct", "tax office", "urząd skarbowy", "PIT", "e-Urząd Skarbowy", "do I owe tax", "my tax refund".
metadata:
  version: "1.2.0"
  last-verified: "2026-12-07"
  valid-for-tax-year: "2025"
  review-after: "2027-02-15"
  sources: "pit11-form-29,pit36-brochure-2025,pit-act,mf-pit11-page,podatki-pit-forms"
---

# Tax office (urząd skarbowy) check

> **Verified 2026-12-07** · review after 2027-02-15 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` first.

These rules change yearly. Verify each deadline and amount on podatki.gov.pl for the current tax year.

## Access

- **e-Urząd Skarbowy:** https://www.podatki.gov.pl → "e-Urząd Skarbowy". The user logs in (login.gov.pl / Profil Zaufany / bank).
- **Twój e-PIT:** the same portal, from mid-February.

## What to check (read-only unless the user asks to file)

1. **Competent office (właściwy urząd skarbowy):**
   - For the annual return it is the office for the place of **residence on the day the return is filed** (art. 45 ust. 1b PIT act; if the user has already left Poland, the last Polish residence). Big cities have several offices; the address decides.
   - Compare it with what the user stated elsewhere, e.g. in the labour-office registration.
   - Find the office's official address and e-Doręczenia address on its own site, kas.gov.pl.
2. **Personal data in e-US:** address of residence, bank account for refunds (**the user updates this themselves**), contact e-mail.
   - After a move, the data must be updated (ZAP-3 / via e-US).
3. **Tax residency:** if the user lived in Poland more than 183 days in the year or has their centre of vital interests in Poland, they are a Polish tax resident and taxed on worldwide income.
   - If they also have income or residency elsewhere, flag a double-taxation treaty question. Recommend KIS 22 330 03 30 or an adviser; don't decide it.
4. **Documents from payers** (review each PIT-11 field by field with [PIT-11.md](PIT-11.md)):
   - PIT-11 from each employer (due by the end of February). Also check the labour office (PIT-11 for benefits) and ZUS (PIT-40A).
   - Download them to `documents/1_source_documents/07_tax/<year>/`.
5. **Twój e-PIT (PIT-37 etc.):**
   - Is a pre-filled return available? Was it accepted automatically on 30 April?
   - **Check the deductions/reliefs** before acceptance: joint filing with a spouse, children, internet, IKZE, return-to-work (relief for return), tax-free allowance.
   - Joint filing requires both spouses to be residents (or an EU/EEA exception). Verify.
6. **Payments:** the balance of the tax account (mikrorachunek podatkowy), arrears, refunds, and their status.
7. **e-US inbox:** letters, decisions, requests. Note deadlines; a letter counts as delivered as per `pl-check-box`.

## Income outside the PIT-11

Do any of these apply: shares, ETFs, CFDs, crypto, foreign savings interest or dividends, a foreign broker or app? If yes, use `pl-report-extra-income`. It usually means a separate **PIT-38**, and Twój e-PIT pre-fills that only from PIT-8C.

## Job loss / new job specifics

- Severance pay (odprawa) is taxed as employment income on the PIT-11.
- Unemployment benefit (zasiłek) is taxable. The labour office issues a PIT-11.
- PPK:
  - the employer's PPK contribution is taxable income and is already included on the PIT-11;
  - an early PPK withdrawal (zwrot) triggers capital-gains tax, withheld by the institution;
  - see `pl-check-ppk` section D.
- Several employers in one year means several PIT-11s. A higher bracket or tax-free allowance double-counting can cause a top-up payment; warn the user early.

## Output

A summary with:
- the competent office (address, e-Doręczenia),
- data that needs updating,
- documents received or missing,
- the return status and the deadline (normally 30 April),
- expected refund or payment,
- open questions for KIS or an adviser.

Save it to `documents/3_ready_packages/tax_summary_<date>.md` and update the case log.

**Never submit a return or change the bank account without the user doing the final step.**
