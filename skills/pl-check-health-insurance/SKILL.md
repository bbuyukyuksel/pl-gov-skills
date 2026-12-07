---
name: pl-check-health-insurance
description: Check whether a person in Poland (and their spouse, children, parents) has public health insurance with NFZ right now, under which title, since when and until when, and fix gaps. Covers eWUŚ status on the patient account (IKP, pacjent.gov.pl / mojeIKP), insurance data and self-made certificates in eZUS, insurance titles (umowa o pracę, umowa zlecenie, JDG, registered unemployed, student, family member via ZUS ZCNA, pensioner), the 30-day rule after insurance ends, voluntary insurance with NFZ (dobrowolne ubezpieczenie zdrowotne, monthly contribution, entry fee after a gap), EU citizens (EHIC/EKUZ, S1), non-EU students and permit holders, what to show at a clinic, and what to do when eWUŚ is red. Use on "am I insured", "czy mam ubezpieczenie", "NFZ", "eWUŚ", "czerwony eWUŚ", "eWUŚ shows red", "ubezpieczenie zdrowotne", "dobrowolne ubezpieczenie", "insure my wife/child", "lost my job, am I still covered".
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-06-07"
  sources: "health-care-act,social-insurance-act,nfz-voluntary-insurance,nfz-ewus-red,nfz-eu-citizens-in-poland,pacjent-ikp-faq,pacjent-ikp-login,pacjent-ekuz,zus-family-members,zus-self-certificates"
---

# Public health insurance (NFZ): check and fix

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first. This skill is read-only, except section 4, which can lead to a submission (NFZ contract, ZUS forms). Only the user logs in, signs, and pays.

**The act** used here is the *ustawa z dnia 27 sierpnia 2004 r. o świadczeniach opieki zdrowotnej finansowanych ze środków publicznych*: "u.ś.o.z.", text Dz.U. 2025 poz. 1461 plus later amendments. **Terms:**
- **NFZ** (Narodowy Fundusz Zdrowia): the public health fund.
- **eWUŚ:** the online check a clinic runs on your PESEL.
- **tytuł ubezpieczenia:** the legal reason you are insured.
- **płatnik:** whoever registers you and pays for you, e.g. the employer.

## 0. Sources

| id | What | Used for |
|---|---|---|
| `health-care-act` | u.ś.o.z., ELI DU/2004/2135 (text DU/2025/1461, amendments to 2026 checked) | art. 2, 3, 5 pkt 3, 50, 66–69, 73, 75, 76, 87 |
| `social-insurance-act` | ustawa o systemie ubezpieczeń społecznych, ELI DU/1998/887 (text DU/2026/1474) | art. 13 start/end dates, art. 36 ust. 4 seven days to register |
| `nfz-voluntary-insurance` | nfz.gov.pl, "Jak ubezpieczyć się dobrowolnie" | amounts, documents, steps |
| `nfz-ewus-red` | nfz.gov.pl, "Co zrobić, gdy eWUŚ wyświetli nas na czerwono" | red-status steps |
| `nfz-eu-citizens-in-poland` | nfz.gov.pl, "Leczenie obywateli państw UE/EFTA w Polsce" | EKUZ, S1 |
| `pacjent-ikp-faq`, `pacjent-ikp-login`, `pacjent-ekuz` | pacjent.gov.pl | IKP screens, login, EKUZ |
| `zus-family-members`, `zus-self-certificates` | zus.pl | ZCNA, eZUS certificates |

## 1. Intake (add to the case log)

- For each person: citizenship (PL / EU-EFTA-UK / other), residence title, and whether they have a PESEL. eWUŚ works on PESEL (art. 50 ust. 3).
- The user's current and past work: type (umowa o pracę, zlecenie, JDG), start and end dates, and unpaid leave (urlop bezpłatny).
- Status: student or doctoral student, registered unemployed, pensioner, receiving sick pay (zasiłek chorobowy).
- Family members: spouse, children (age, still in school or studying?), parents living in the same household. Who registered each of them, and when.
- The question: "insured today?", "gap in the past?", "the clinic says red", or "going abroad".

## 2. Check the status

**A. IKP: pacjent.gov.pl or the mojeIKP app** (`pacjent-ikp-faq`)

1. The user logs in with Profil Zaufany, online banking or e-dowód (`pacjent-ikp-login`).
2. Under "Moje konto", the box "Twoje ubezpieczenie zdrowotne" shows whether NFZ confirms the right to care.
3. The tile "Zobacz składki" leads to two sections:
   - "Twoje składki ubezpieczeniowe": everyone who registered the user, and the date of the last recorded contribution;
   - "Podsumowanie składek na ubezpieczenie i kosztów refundacji": the amount paid per month.
4. The last recorded contribution usually belongs to the month before the current one. This is normal, not a gap.
5. Children: the parent who registered the child sees the child's IKP. After a new registration, the IKP can take up to 21 days to update (`pacjent-ikp-faq`).
6. eWUŚ data is updated daily, mainly from ZUS and KRUS (`nfz-ewus-red`).

**B. eZUS** (`zus-self-certificates`; full contribution review: `pl-check-zus`)

1. The user logs in, opens [Ubezpieczony], then [Zaświadczenia – ubezpieczenia] in the side menu.
2. They pick the data they need:
   - "dane o aktualnych zgłoszeniach do ubezpieczeń" (current registrations);
   - "informacje o członkach rodziny zgłoszonych do ubezpieczenia zdrowotnego" (family members registered);
   - and, if useful, contribution bases or breaks in work.
3. The PDF carries a qualified ZUS e-seal. It is good proof for a clinic or the NFZ. Save it to `documents/1_source_documents/03_ZUS/`.

**C. Read the result.** Write down for each person:
- insured yes/no;
- the title and the payer (płatnik);
- the start date;
- the expected end (section 3) and the 30-day tail (section 4).

## 3. Insurance titles

| Who | Insured from → until | Who registers | Proof |
|---|---|---|---|
| Employee (umowa o pracę) | the day the employment starts → the day it ends (art. 69 ust. 1 u.ś.o.z. → art. 13 pkt 1 sus) | employer, within 7 days (art. 74 ust. 1; art. 36 ust. 4 sus) | eZUS certificate; employer's ZUS ZUA |
| Umowa zlecenie | the start date in the contract → the day it is terminated or expires (art. 13 pkt 2 sus) | the commissioning party, as above | same |
| Sole trader (JDG) | start of the business → end; **not covered during suspension** (art. 66 ust. 1 pkt 1 lit. c; art. 13 pkt 4 sus) | self (art. 74 ust. 3, CEIDG/ZUS) | eZUS certificate |
| Registered unemployed | the day unemployed status is granted → the day it is lost (art. 73 pkt 7) | the county labour office, PUP (art. 75 ust. 9) | PUP decision; see `pl-notify-job-change` |
| Student / doctoral student with no other title | from their declaration, not before the first semester → graduation or removal (art. 73 pkt 4) | the university (art. 75 ust. 4) | university certificate |
| Pensioner (emerytura/renta) | the day payment is due → the day it stops (art. 72 ust. 1) | ZUS/KRUS/payer, by the 15th of next month (art. 75 ust. 1) | pension decision |
| Family member: spouse; child to 18, to 26 if in school or university, no limit with a severe-disability certificate; ascendants in the same household (art. 5 pkt 3) | from the day of registration (art. 67 ust. 3) | the insured person tells their płatnik within **7 days**; self-registered people (JDG, voluntary) file **ZUS ZCNA** themselves (art. 67 ust. 3, `zus-family-members`) | eZUS certificate, family section |
| Voluntary (NFZ contract) | the date in the contract (not before the application) → end of the contract, or after **1 month of unbroken arrears** (art. 68 ust. 5) | self: contract with NFZ, then ZUS ZZA (code 24 10 XX) + ZCNA (`nfz-voluntary-insurance`) | the contract + proof of payment |

- A child or spouse registered "through you" is deregistered with you when your title ends (art. 76a ust. 1).
- With **every new płatnik** (new job, new contract), the family must be registered again (`zus-family-members`, `nfz-ewus-red`). This is the most common cause of a red status for children.
- One registration per family member is enough. Grandchildren can be registered only if neither parent is insured (art. 67 ust. 3a).
- **Unpaid leave:** the right to care ends 30 days after the leave starts (art. 69 ust. 3).

## 4. Gaps and fixes

**The 30-day rule.** The right to care **ends 30 days after the insurance obligation ends** (art. 67 ust. 4). The same applies to voluntary insurance (art. 68 ust. 12). Extensions:
- **Graduates:** after secondary school, 6 months; after studies or doctoral school, 4 months after completion or removal (art. 67 ust. 5).
- **Sick pay:** the person and their family stay covered while they receive sickness or accident benefit after the title ended (art. 67 ust. 6).
- **Pension application:** they stay covered while the claim is pending (art. 67 ust. 7).

**Fix by situation:**

| Situation | Fix |
|---|---|
| Job ended, no new job | Register as unemployed at the PUP: cover from the day of status (art. 73 pkt 7), family included. Use `pl-notify-job-change`. Do it before day 30. |
| New job, but the status is red | Ask the employer whether ZUS ZUA (and ZCNA for family) was sent; the deadline is 7 days (art. 36 ust. 4 sus). Check eZUS. |
| Spouse or child is red | The insured parent tells their płatnik within 7 days (art. 67 ust. 3); JDG or voluntary: file ZCNA. Repeat after every change of payer. |
| Spouse has no own title | Register them as a family member. This costs no extra contribution (`nfz-voluntary-insurance`). |
| No title possible (not working, not unemployed, not a family member) | Voluntary insurance, below. |
| Should have been registered but wasn't | If the cause was a missing registration and it is fixed within **30 days** of the treatment (or of NFZ's notice), NFZ does not recover costs (art. 50 ust. 18a–18b). |

**Voluntary insurance** (art. 68; `nfz-voluntary-insurance`)

- **Who:** a person who lives in Poland and has no mandatory title, is not a family member of an insured person, and is not insured in another EU/EFTA country (art. 68 ust. 1; NFZ page).
  - Non-EU foreigners need a karta pobytu or permit decision, or a work visa. A permit under art. 181 ust. 1 of the foreigners act does not qualify (`nfz-voluntary-insurance`).
- **Contribution:** 9% of the declared income, and at least 9% of the average wage (przeciętne wynagrodzenie) of the previous quarter, as announced by GUS (art. 68 ust. 4 pkt 1, art. 5 pkt 31, art. 79 ust. 1).
  - **October–December 2026: at least 844,77 zł/month** (base 9 386,28 zł, Q3 2026).
  - The amount changes every quarter. **Verify it on the NFZ page for 2027.**
  - Pay monthly by the **20th of the next month** (art. 87 ust. 1c), with a ZUS DRA declaration, into the user's ZUS account.
- **Entry fee (opłata dodatkowa)** after an unbroken gap (art. 68 ust. 8). Shown as % of the base, with the Q4 2026 minimum:

  | Gap | % of base | Q4 2026 minimum |
  |---|---|---|
  | under 3 months | no fee | – |
  | 3 months to 1 year | 20% | 1 877,26 zł |
  | 1 to 2 years | 50% | 4 693,14 zł |
  | 2 to 5 years | 100% | 9 386,28 zł |
  | 5 to 10 years | 150% | 14 079,42 zł |
  | over 10 years | 200% | 18 772,56 zł |

  - The fee is paid **before signing** the contract, to the regional NFZ office (oddział wojewódzki, OW).
  - NFZ may waive the fee or allow at most 12 instalments in justified cases (art. 68 ust. 11).
  - There is no fee for the foreign students and the other groups in art. 3 ust. 2 (art. 68 ust. 9).
- **Steps** (`nfz-voluntary-insurance`):
  1. Application in 2 copies, with the declaration on page 2, plus ID.
  2. Proof of the last insurance, e.g. świadectwo pracy, ZWUA, or the PUP decision.
  3. Proof of the fee payment, if any.
  4. Send it to the OW for the place of residence (in person, by post or by e-Doręczenia), then sign the contract.
  5. ZUS ZZA 24 10 XX, plus ZCNA for family members.
- Before sending: show the user the summary (`pl-gov-basics` §1). The user signs and pays; the agent never types the IBAN.

## 5. Special cases

- **EU/EFTA/UK citizens:**
  - Working in Poland: the same as section 3.
  - Visiting or studying here, insured at home: **EKUZ (EHIC)** covers only necessary, unplanned care. Show it at every visit.
  - Living here but insured in another state: register form **S1** at the OW for the place of residence. The OW issues a *poświadczenie*, and with a PESEL the clinic checks eWUŚ (`nfz-eu-citizens-in-poland`, art. 52).
- **Insured in Poland and travelling:** apply for EKUZ in IKP ("Moje konto") or mojeIKP ("Ubezpieczenie zdrowotne za granicą" > "Wniosek o EKUZ"); adult pupils and students attach their ID (`pacjent-ekuz`). The NFZ issues EKUZ under art. 51.
- **Non-EU foreigners:**
  - They count as insured only if they hold a qualifying title (work visa, temporary or permanent permit, EU long-term resident, and others) **and** are under mandatory insurance (art. 66) or voluntarily insured (art. 68): art. 3 ust. 1 pkt 2.
  - Anyone non-EU who is under mandatory insurance as a worker, contractor or JDG is also insured (art. 3 ust. 1a).
  - Their family members are insured only if they live in Poland (art. 3 ust. 2 pkt 6).
  - The free care for all under-18s and pregnant women in art. 2 ust. 1 pkt 3–4 applies only to Polish citizens and to refugee/protection status holders (plus narrow cases). A foreign child must be registered as a family member.
- **Non-EU students** (not of Polish origin and without a Karta Polaka):
  - Not covered by the university (art. 66 ust. 1 pkt 20). They take voluntary insurance (art. 3 ust. 2 pkt 1).
  - The base is the special care allowance (art. 68 ust. 4 pkt 3): **55,80 zł/month** (base 620 zł, NFZ page; verify).
  - No entry fee. They **cannot register family members** (`nfz-voluntary-insurance`).
  - Extra documents: passport copy, visa or karta pobytu, a student certificate under 30 days old, and proof of residence in Poland.
- **Students with Polish origin or a Karta Polaka:** the university registers them (art. 3 ust. 1 pkt 3a; art. 75 ust. 4).

**At the clinic** (art. 50, as amended by Dz.U. 2026 poz. 791):
- **ID:** the act lists dowód osobisty, passport, driving licence, mObywatel, and a school ID for under-18s (art. 50 ust. 2 pkt 1). A karta pobytu is not on this list, so foreigners should carry their passport (verify with the clinic). The clinic then checks eWUŚ by PESEL.
- **If eWUŚ is red but the user is insured:**
  1. Show another proof, e.g. the eZUS certificate, an employer certificate, or a current ZUS registration (art. 50 ust. 6; `nfz-ewus-red`).
  2. Otherwise, sign the written statement with the clause *"Posiadam prawo do korzystania ze świadczeń opieki zdrowotnej finansowanych ze środków publicznych."* (art. 50 ust. 6–7). It can also be filed through IKP (art. 50 ust. 2b).
  3. Then clear it up with the payer, or with the NFZ OW (`nfz-ewus-red`).
- **A false statement is costly:** the patient pays the costs. There is an exception for a justified mistaken belief (art. 50 ust. 16–17). NFZ does not pursue amounts up to 500 zł (art. 50 ust. 23).
- **Emergencies:** care is given anyway. The patient must bring proof or the statement within 14 days, or within 7 days after a hospital stay ends (art. 50 ust. 11).

## 6. Output

Save `documents/3_ready_packages/Health_insurance_status_<date>.md` with:
- a table per person: name (initials), insured yes/no, title, płatnik, from, until, end of the 30-day tail;
- the gaps found and the fix chosen (section 4), with the deadline (e.g. "register at the PUP by <date>", "employer: ZCNA within 7 days");
- the voluntary insurance cost, if relevant: monthly contribution plus the entry fee band, marked "amount for quarter X; verify";
- the proofs saved (eZUS certificate PDF, IKP screenshot by the user);
- the footer "Rules as of 2026-12-07".

Update `CASE_LOG.md` with reminders, e.g. "check IKP after the 20th", "day 30 after the job ends = <date>".

## 7. Hard rules

- Read-only by default. The user logs in to IKP, eZUS and mojeIKP; the agent never types passwords, SMS codes, or the IBAN for the NFZ fee or ZUS.
- Never advise signing the art. 50 statement unless the user really has a title. Explain the cost risk (art. 50 ust. 16).
- Amounts change every quarter (GUS). Re-read the NFZ page before quoting a contribution or fee for a payment.
- Don't guess the competent NFZ office: it is the OW for the voivodeship of residence. Take its address from nfz.gov.pl.
- Health insurance ≠ sick pay. For contributions and sick-pay eligibility, use `pl-check-zus`. For unemployment registration and the residence-permit notice, use `pl-notify-job-change`.
