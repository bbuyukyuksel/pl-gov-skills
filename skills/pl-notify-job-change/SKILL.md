---
name: pl-notify-job-change
description: Guide a foreigner in Poland through what must be reported when they LOSE a job or START a new one - notifying the voivode for work-linked residence permits (EU Blue Card, single permit), registering as unemployed at the labour office (KRB on praca.gov.pl, zasiłek, NFZ cover), and reporting a new job to the labour office. Collects the right documents, picks the competent authority and verifies its official address first. Use on "I lost my job", "I was fired / laid off", "my contract ended", "I found a new job", "register as unemployed", "notify the voivode".
metadata:
  version: "1.2.0"
  last-verified: "2026-12-07"
  sources: "labour-market-act"
  review-after: "2027-06-07"
---

# Job loss or new job: who to notify, with what, by when

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` first. Sending letters is covered by `pl-check-box`. The KRB form details are in [KRB.md](KRB.md).

## Step 0: Facts first (ask, don't assume)

Collect and write these into the case log:
1. **Residence title:**
   - Permit type: Blue Card, single permit (jednolite), long-term resident / permanent (these usually need no notice), or EU citizen.
   - Which voivode issued it (printed on the card) and its validity.
   - For a Blue Card: how long held in total (≥ 2 years changes the protection period).
2. **Employment:**
   - Employer's legal name, KRS/NIP and registered seat (siedziba, from KRS; it may differ from the office where the user worked).
   - Start date, **legal end date** (last day of the employment relationship, not the last working day), contract type and termination basis.
   - Who terminated: the employer, mutual agreement, the user resigned, or the contract expired.
3. **Documents in hand:**
   - Termination letter (wypowiedzenie / porozumienie).
   - **Świadectwo pracy.** The employer must hand it over on the last day of employment. If that is objectively impossible, it must post or deliver it **within 7 days** (art. 97 § 1 KP). If it is late, draft a polite request (see A4).
   - Contracts, diplomas plus sworn translations, a ZUS contribution history (see `pl-check-zus`).
4. **Where the user actually lives** (city/district) and whether they have an active meldunek. Check the PESEL register on gov.pl ("Wgląd do danych w rejestrze PESEL"); see `pl-register-address`.

## A. Job LOSS

### A1. Notify the voivode (work-linked permits only)

- **Who:** permit holders whose permit depends on the job, e.g. Blue Card or single permit. Verify the current rule and deadline on mos.cudzoziemcy.gov.pl, the voivode's site or isap.sejm.gov.pl.
  - At the time of writing: Blue Card holders must notify **within 15 working days** of losing the job.
  - Protection: the permit is not revoked during **3 months** of unemployment, or **6 months** if the Blue Card has been held for ≥ 2 years.
  - Re-verify this before telling the user.
- **To whom:** the voivode that **issued** the permit, i.e. the one printed on the card, not the one for the current address.
  - Find the voivode office's **official e-Doręczenia address** on its own website (see `pl-check-box` section C).
- **Content:** a short signed letter (zawiadomienie o utracie pracy) with:
  - name, date of birth, citizenship, PESEL, card number, permit type and decision number if known,
  - address and e-Doręczenia address,
  - employer data,
  - the end date of employment and the reason,
  - a statement that the user is looking for work and will register as unemployed,
  - attachments: termination letter, copy of the residence card.
- **How:** an e-Doręczenia letter signed with Profil Zaufany, or a registered letter (list polecony) as a fallback.
  - Download both proofs (wysłania / otrzymania) and file them under `documents/2_submissions/NN_voivode_<topic>_<date>/proofs/`.

### A2. Register as unemployed (labour office, KRB)

- **Why quickly:**
  - The registration date starts the status, the benefit (zasiłek: from the registration day, if in the **18 months before registration** the user worked a total of **at least 365 days** with pay of at least the minimum wage and Fundusz Pracy contributions, art. 218 ust. 1 of the 2025 labour-market act) and NFZ health insurance for the user and declared family members.
  - Health cover from the job lasts only about 30 days after it ends.
- **Which office:** the powiatowy urząd pracy (PUP) for the place of **residence**. In big cities it is a municipal office, e.g. Warszawa → Urząd Pracy m.st. Warszawy; check the city's site for the exact name.
  - No meldunek? The user can still register where they actually live. Note it, and suggest fixing the meldunek (`pl-register-address`).
- **How:** online at praca.gov.pl:
  - the user creates an account and logs in,
  - service "Rejestracja – osoba bezrobotna (KRB)",
  - signed with Profil Zaufany.
  - Field-by-field notes: [KRB.md](KRB.md).
- After sending:
  - Download the UPO / sent document from Sprawy → Dokumenty wysłane.
  - Watch the praca.gov.pl inbox, e-mail and e-Doręczenia for the **summons to the first visit**. Missing it can cost the status.
  - Add the świadectwo pracy later through the PSZ-KRBU form if it was missing.
- **Obligations to tell the user:**
  - Report **any change** in the data or statements given at registration within **7 days**, online or in person (art. 62 ust. 1).
  - Report anything that ends the status (a job, umowa zlecenie / o dzieło, a business, leaving Poland…) within **7 days** (art. 67).
  - **Sick leave:** tell the PUP within **2 days** of the doctor's certificate (e-ZLA) and deliver its printout within **7 days** of receiving it (art. 239 ust. 2). It matters most while the benefit is paid.
  - Appear when summoned; missing a visit without a valid reason can cost the status.
  - The status lasts **3 years from registration** unless lost earlier; it is extended by a form of help still in progress and by maternity (art. 63). After it ends, registering again is possible after 90 days.
  - Source: ustawa z 20 marca 2025 r. o rynku pracy i służbach zatrudnienia, consolidated text Dz.U. 2026 poz. 1575 (manifest id `labour-market-act`).

### A3. Side checks

- ZUS:
  - Is the employer's deregistration (ZUS ZWUA) visible?
  - Is the last month's contribution report in?
  - Health insurance status (eWUŚ on pacjent.gov.pl).
  - See `pl-check-zus`.
- Lease: some leases allow early termination on documented job loss. Read the lease.
- Tax: the employer issues PIT-11 by the end of February. See `pl-check-tax-office`.
- PPK: the user can see their PPK accounts themselves on MojePPK with login.gov.pl. There's no need to ask the employer. See `pl-check-ppk`.

### A4. Documents to request from the former employer

Ask only for what the user can realistically get and will actually use. A certificate of current employment (zaświadczenie o zatrudnieniu) is pointless once the job has ended; a reference letter only if the user wants one.

| Document | Why | Rule / timing (verify) |
|---|---|---|
| **Świadectwo pracy** | labour office (KRB), next employer, leave and seniority | Last day, or posted within 7 days (art. 97 § 1 KP). Correction request within **14 days of receipt**; court within 14 days of a refusal (art. 97 § 2¹ KP). |
| Final payslip | final salary, odprawa, leave equivalent (ekwiwalent), deductions | With the final payroll |
| Payslips for the year (PDF) | tax return, proof of income, a mortgage or a visa | Ask before portal access is switched off |
| **PIT-11** | annual PIT return | By the end of February of the next year. If employment ended during the year, also on a **written request within 14 days** (art. 39 PIT act). Ask for it to go to a private e-mail address or by post. |
| Private medical care end date | to avoid a gap in cover | if the employer provided it |

**Practical steps:**
1. Ask the former manager or HR contact who handles payroll after the end of employment, and **ask for an e-mail address**. Large employers usually have a shared payroll mailbox.
2. Write one polite e-mail from the user's **private** address, with numbered items and a postal address for the originals.
3. Record the answers in the case log: promised dates, contact address, what still has to be requested later (e.g. PIT-11 in February).
4. Set reminders:
   - świadectwo pracy not arrived about a week after the legal deadline → a gentle follow-up,
   - when it arrives → check it within 14 days (dates, termination basis, leave used, seniority), then add it to the KRB through PSZ-KRBU.
5. The user sends every message. The agent drafts them and saves the drafts under `documents/9_temp_drafts/`.

## B. NEW job

1. **Labour office:** if registered as unemployed, notify the PUP **within 7 days** (praca.gov.pl → "Informacja o podjęciu zatrudnienia" or a general letter) and ask for deregistration. Save the proof.
2. **Voivode / permit:**
   - Check whether the new job fits the current permit or needs a change.
   - Blue Card: a change of employer during the first period may need a notification or a new permit. Single permit: usually a new permit or a change.
   - **Verify on mos.cudzoziemcy.gov.pl and the voivode's site.** Draft the notice/application, send it via `pl-check-box` and file the proofs.
3. **Ask the new employer for ZUS registration (ZUA)**, then confirm it in eZUS after about 7 days.
4. **PPK:** the new employer will open a new PPK account (automatically for ages 18–54) unless the user opts out in writing. Decide with the user whether to opt out, transfer the old balance, or leave it. See `pl-check-ppk` section C.

## Output for the user

A checklist table: action, authority (with verified address), deadline (date), status, proof file.

Then list the open items with dates: świadectwo pracy, first labour-office visit, ZUS check.
