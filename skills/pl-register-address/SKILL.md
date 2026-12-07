---
name: pl-register-address
description: Help a foreigner in Poland check and register their address (zameldowanie na pobyt czasowy/stały, wymeldowanie) - check the current meldunek in the PESEL register, check the lease documents are sufficient, merge them into one PDF, pick online vs in-office route (online e-service is only for PL/EU/EFTA citizens), download and pre-fill the official form, find the right city office and appointment. Use on "meldunek", "zameldowanie", "register my address", "do I have meldunek".
metadata:
  version: "1.1.0"
  last-verified: "2026-12-07"
  sources: "population-register-act"
  review-after: "2027-06-07"
---

# Address registration (meldunek) for foreigners

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` first.

## 1. Check the current state

1. The user logs in to gov.pl and opens **"Wgląd do danych w rejestrze PESEL"** (view your PESEL register data). Read and log:
   - current zameldowanie stałe / czasowe (address and dates),
   - past registrations,
   - marital status as registered.
   
   mObywatel is often not available to non-EU card holders; the gov.pl web service works.
2. Explain the duty (ustawa o ewidencji ludności, consolidated text Dz.U. 2026 poz. 384, manifest id `population-register-act`):
   - **Non-EU/EFTA foreigners:** register **no later than the 4th day** after arriving at the address (art. 41 ust. 3). Foreigners staying in Poland **30 days or less** are exempt (art. 42 ust. 2).
   - **EU/EFTA/Swiss citizens and their family members:** by the **30th day** (art. 41 ust. 1–2). Polish citizens: also the 30th day (art. 27).
   - A non-EU foreigner may not declare a temporary stay longer than their legal stay (art. 41 ust. 4).
   - A late registration is an offence (wykroczenie), but registering late is still better than not at all: register as soon as possible.
   - The temporary registration lasts until the date declared (max. the lease end, or the permit end).
   - It is also used by other offices: labour office, tax office, voivode.

## 2. Check the documents (title to the flat)

Ask for **all** housing documents: the main lease (umowa najmu), every annex (aneks), the handover protocol. Read them and check:

| Check | Why |
|---|---|
| The user is named as tenant, or as a co-resident in an annex | proves the right to live there |
| Exact address, flat number and postcode match | |
| Lease period covers **today** (look at the latest annex) | expired leases don't count |
| **Signed by both parties** (look for unsigned drafts) | unsigned = worthless |
| Lessor = owner? (look for a KW number, an "owner" clause) or a sublease (podnajem) with owner consent | sublease needs a further title document |
| Family members named (for their own registration) | |

Common traps:
- The main contract plus a period-only annex: both are needed.
- Impossible or inconsistent dates (e.g. "31.06", or an end date before the start) are usually typos, but point them out.
- Missing pages, or unsigned annexes found in Downloads: search the user's Downloads/Drive exports for other versions and compare hashes.

Then:
- Copy the files into `documents/1_source_documents/06_housing/` with SIGNED / UNSIGNED in the names.
- Build one merged PDF (main lease, protocol, annexes in order) plus a compressed copy under about 5 MB, both in `documents/3_ready_packages/`:
  - use a venv with pypdf + Pillow,
  - resize page images to about 1800 px, JPEG quality about 70,
  - check that a page is still readable.

## 3. Choose the route

- **Online** (gov.pl "Zamelduj się na pobyt stały lub czasowy dłuższy niż 3 miesiące"):
  - Requires Profil Zaufany **and an e-Doręczenia box** (since 1.01.2026).
  - **The e-service has been only for citizens of Poland, the EU and EFTA.** The form blocked other foreigners at step 1: "Usługa elektroniczna jest przeznaczona dla obywateli Polski, państw Unii Europejskiej i EFTA."
  - Since 1 January 2026 the act requires **personal attendance** only from non-EU foreigners **without a PESEL** (art. 40 ust. 3). The e-service may follow: check step 1 of the form again before sending a non-EU user with a PESEL to the office, and record what it says.
  - Otherwise non-EU users go to the office. Do not waste their login: ask for citizenship first.
- **In the office** (urząd gminy / miasta of the place of residence):
  - **Documents:**
    - the form "zgłoszenie pobytu czasowego" (or "stałego"),
    - a valid passport,
    - the residence document (karta pobytu / visa / decision),
    - **the original** lease + annexes, or the owner signs the form's confirmation box.
  - **Cost:** registration is free; the certificate (zaświadczenie) is 17 zł if wanted.
  - Registration is done on the spot.
  - Each adult registers themselves, or uses a written power of attorney.

## 4. Prepare the form

1. Download the official PDF from the gov.pl service page ("Co musisz przygotować" → formularz zgłoszenia pobytu czasowego). Ask the user before downloading.
2. If it has form fields, fill them with pypdf. If not, produce a filled "data sheet" with the exact values and a field-by-field guide for handwriting it.
3. Values: surname, name(s), PESEL, date and place of birth, citizenship, the address of the flat (with gmina), the period "do" (the lease end), the previous address if any.
4. **Leave the signature and the owner-confirmation box blank.** The user and the lessor sign by hand.

## 5. Find the office and appointment

- Search the city's official site for the meldunek / ewidencja ludności department, its branches and the online booking system.
  - The department name differs per city (e.g. "Wydział Spraw Administracyjnych" or "Urząd Dzielnicy" in Warsaw).
  - Verify the branches and the booking page on krakow.pl.
- Give the user: address, hours, booking link, the document checklist.
- Suggest that spouses go together.

## 6. After

- Re-check the PESEL register data. Store the zaświadczenie (if taken) in `documents/1_source_documents/06_housing/`.
- Update the case log.
- Remind the user: other offices (labour office, tax office) may need to be told about the address change within their deadlines (labour office: 7 days).
