---
name: pl-digital-identity
description: Set up and use the Polish digital identity that every other e-service needs, for a foreigner in Poland - get a PESEL number at the gmina, check and restrict it (zastrzeżenie PESEL), create or extend Profil Zaufany (bank login, video call, confirmation point), understand what the mObywatel app and mObywatel.gov.pl offer to non-Polish citizens, choose a login.gov.pl method, and pick the right signature (podpis zaufany, podpis osobisty, qualified signature). Use when the user says "I have no PESEL", "how do I get Profil Zaufany", "my Profil Zaufany expired", "zastrzeż PESEL", "can I use mObywatel as a foreigner", "login.gov.pl doesn't work", "podpis zaufany", or before any task in another pl-* skill that needs a gov.pl login.
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-06-07"
  sources: "population-register-act,informatization-act,mobywatel-act,gov-pesel-foreigners,pz-faq,pz-security,mc-zastrzez-pesel,mc-zastrzez-pesel-app,mobywatel-regulamin-49,gov-mobywatel,pz-home"
---

# Digital identity in Poland: PESEL, Profil Zaufany, mObywatel

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first for the shared rules. The mailbox (e-Doręczenia) is in `pl-check-box`.

The chain: **PESEL** → **Profil Zaufany** (or another login.gov.pl means) → every e-service (e-Doręczenia, ZUS PUE/eZUS, e-Urząd Skarbowy, mObywatel.gov.pl, MOS). Without a PESEL there is no Profil Zaufany.

## 0. Sources

| id | What | Where |
|---|---|---|
| population-register-act | Ustawa o ewidencji ludności (Dz.U. 2026 poz. 384): PESEL art. 15–22, restriction art. 23a–23m | ELI DU/2010/1427 |
| informatization-act | Ustawa o informatyzacji… (Dz.U. 2026 poz. 1241): login art. 20a, Profil Zaufany art. 20aa–20cb | ELI DU/2005/565 |
| mobywatel-act | Ustawa o aplikacji mObywatel (Dz.U. 2026 poz. 1232): art. 2–4, 7, 10, 14 | ELI DU/2023/1234 |
| gov-pesel-foreigners | "Uzyskaj numer PESEL – usługa dla cudzoziemców" | https://www.gov.pl/web/gov/uzyskaj-numer-pesel-dla-cudzoziemcow (EN: …/uzyskaj-numer-pesel--usluga-dla-cudzoziemcow-en) |
| pz-faq / pz-security | Profil Zaufany FAQ and security page | https://www.gov.pl/web/profilzaufany/najczesciej-zadawane-pytania2 · …/bezpieczenstwo |
| mc-zastrzez-pesel(-app) | Ministry of Digital Affairs articles on PESEL restriction | https://www.gov.pl/web/cyfryzacja/zastrzez-pesel-i-ciesz-sie-spokojem · …/chron-swoje-dane-z-mobywatelem-zastrzez-numer-pesel-w-aplikacji |
| mobywatel-regulamin-49 | mObywatel app terms v49.0.0 | https://www.gov.pl/attachment/f6269d9a-5c60-403f-9147-8936fdc38399 |

Quotes for every rule: `sources/verification/pl-digital-identity.md` (repo).

## 1. Intake

Ask only what the case log (see `pl-gov-basics` §2) does not already have:
- Citizenship (EU/EFTA/UK or not; Ukrainian under the special act?) and residence title.
- PESEL: yes / no / "I think so" (it may have been assigned at meldunek without the user noticing).
- Meldunek (registered address) for a stay over 30 days: yes / no.
- Polish bank account with online banking; which bank.
- Phone number: Polish or foreign.
- Existing Profil Zaufany: username known? last confirmation date? (valid 3 years).
- Goal: which e-service is the user trying to reach?

## 2. PESEL (11-digit personal ID number)

### 2a. Get one
| Situation | Route | Basis |
|---|---|---|
| Foreigner living in Poland who registers residence (zameldowanie) for over 30 days | Assigned automatically (z urzędu) when the gmina registers the address. See `pl-register-address`. | art. 16 ust. 1, art. 17 ust. 1 pkt 2; gov-pesel-foreigners |
| Cannot register, but a law requires a PESEL (e.g. ZUS, tax office, employer) | **Wniosek o nadanie numeru PESEL** (paper form from gov.pl or the gmina), signed by hand, filed at **any** gmina office | art. 7 ust. 2, art. 16 ust. 2, art. 18 ust. 1 |
| Non-EU/EFTA/Swiss/UK-agreement foreigner applying | Must appear **in person** (not by post or proxy), except children born in Poland. In force since 1 January 2026. | art. 18 ust. 1a |

- The application must state the **legal basis** (podstawa prawna) that requires a PESEL. Ask the office that wants the PESEL to name the article; write it in. (art. 18 ust. 2; gov-pesel-foreigners)
- Bring an identity document (passport / residence card) proving the data in the form.
- Missing items: the office calls for completion within **7 days**, otherwise the application is left unexamined. (art. 18 ust. 3)
- Free. The gmina accepts it on the spot; the user gets a **powiadomienie o nadaniu numeru PESEL** (notice of assignment). (art. 21; gov-pesel-foreigners) File it in `documents/1_source_documents/01_identity_residence/`.
- Claude can help fill the form as a draft; the user signs by hand and goes in person.

### 2b. Check a PESEL and its restriction status
- Format check (11 digits, date of birth, control digit): art. 15 ust. 2. Only use invented numbers in examples.
- **Is my PESEL restricted?** Sign in to the restriction service (mObywatel.gov.pl / app) and view your own record and the history of who verified it. (art. 23k, 23l)
- **Check someone else's** (e.g. a landlord checking a tenant): free service; needs your login **plus** that person's PESEL and the series/number of their last ID document in the PESEL register (for foreigners: travel document or other identity document). (art. 23j ust. 1–2)
- Paper/e-certificate of your own record: any gmina, on request. (art. 23k ust. 2)

### 2c. Restrict (zastrzeżenie) or lift it
What it does: banks, credit unions, lenders, notaries and telecoms must check the register; with a restricted PESEL you cannot open a bank account, take a loan or instalment purchase, sign a notarial deed, get a duplicate SIM, or withdraw at a branch more than 3× the minimum wage (may be held 12 h). It does **not** block work contracts, doctors, prescriptions, offices, voting, Profil Zaufany, travel. (mc-zastrzez-pesel)

| Way | Who | Basis |
|---|---|---|
| Online service of the Ministry of Digital Affairs (mObywatel.gov.pl), after login.gov.pl login (e.g. Profil Zaufany) | Any adult in the PESEL register, foreigners included | art. 23e ust. 1, ust. 2 pkt 1 lit. a |
| mObywatel app, service "Zastrzeż PESEL" | App users with a valid Certificate (see §4: in practice Polish citizens / Diia.pl) | art. 23e ust. 2 pkt 1 lit. b; regulamin zał. 18 §3 |
| In person at **any** gmina, paper form signed by hand | Anyone; foreigners show a travel document or other ID proving identity and citizenship | art. 23e ust. 2 pkt 2, art. 23i ust. 1 |
| Bank, SKOK or Poczta Polska (restrict only, where offered) | Customers | art. 23f |

- Free. Lifting can be **temporary** with an automatic re-restriction time; after lifting, you cannot restrict again for **30 minutes**. (art. 23d ust. 3, 5)
- Recommended default: keep it restricted, lift it just before opening an account / signing a loan. (mc-zastrzez-pesel-app)
- The user clicks the toggle and confirms; Claude only navigates and explains.

## 3. Profil Zaufany (PZ, "trusted profile")

Free electronic ID for logging in to public systems and creating a **podpis zaufany** (trusted signature). Requirements: a **PESEL**, age 13+, full or limited legal capacity. One valid PZ per PESEL. (art. 3 pkt 14, art. 20ad; pz-faq)

### 3a. Ways to create/confirm it (start at https://pz.gov.pl)
| Method | What it needs | Fit for foreigners | Basis |
|---|---|---|---|
| **Bank or other identity provider** | Online banking at a participating bank that holds your PESEL | Usually the fastest; the list of banks is limited | art. 20c ust. 1 pkt 3; pz-faq |
| **Confirmation point** (punkt potwierdzający): apply online, then visit in person | Identity document, e.g. passport or **karta pobytu** | Works for everyone with a PESEL; any point, also abroad | art. 20c ust. 1 pkt 1, ust. 2–3; pz-faq |
| **Video call** with an official (MS Teams) | Valid **Polish** ID card or Polish passport | Not for foreigners (compares with the Polish ID register) | art. 20cb; pz-faq |
| **e-dowód** (Polish ID with chip) + NFC | Polish ID card | Polish citizens | art. 20c ust. 1 pkt 4; pz-faq |
| **Qualified certificate** (+ NFC reader / Podpis GOV app) | Qualified signature whose certificate contains the PESEL | If the certificate includes the PESEL | art. 20c ust. 1 pkt 2; pz-faq |

Confirmation points by law: consul, tax office head (naczelnik urzędu skarbowego), voivode, ZUS, NFZ (and authorised GP practices), plus approved gminas, banks, Poczta Polska, SKOKs. Find one: https://www.gov.pl/web/profilzaufany/znajdz-punkt-potwierdzajacy-placowke2 (art. 20c ust. 2–3).

**Foreign phone number:** SMS codes may not arrive; call the PZ helpline +48 42 253 54 50 (working days 7–18) to verify the number. (pz-faq)

### 3b. Validity and extension
- Valid **3 years** from confirmation; extend any time by another 3 years. (pz-faq; period set by regulation under art. 20d (verify the regulation))
- Extend online while it is still valid (log in, "Przedłuż ważność"), or by the methods in art. 20c ust. 1 pkt 1, 2, 4. (art. 20c ust. 1a) **Expired = start again** via a method in §3a (verify).
- PESEL data changes update the PZ automatically. (art. 20ad ust. 3–4)
- Authorisation of a podpis zaufany: SMS code, push in mObywatel, or the bank. (pz-faq)

## 4. mObywatel for foreigners

| Channel | What a foreigner with PESEL + PZ can do | Basis |
|---|---|---|
| **mObywatel.gov.pl** (browser) | e-mailboxes (incl. e-Doręczenia), case history, PESEL restriction; log in with login.gov.pl. Other services: check case by case (verify) | gov.pl/web/mobywatel; art. 23e ust. 2 pkt 1 lit. a |
| **mObywatel app** | Legally anyone authenticated with a means containing name + PESEL (art. 4 ust. 1), **but** the terms make the app depend on an activated mObywatel document, which states **Polish citizenship** | mobywatel-act art. 2 pkt 8, art. 7; regulamin §3 ust. 2 |
| **mDowód** (digital ID) | **Polish citizens only** (PESEL + Polish citizenship + login.gov.pl means + certificate) | regulamin zał. 1 §3 |
| **Diia.pl** | Ukrainian citizens covered by the special act: digital residence document in the app | regulamin zał. 8 |
| Student / school ID | Possible on the issuer's own identification | art. 4 ust. 7 |

Tell a non-Ukrainian foreigner: plan on the **website + Profil Zaufany**; the app's ID-based services may not activate (verify on the current app terms before promising anything).

## 5. Logins and signatures compared

login.gov.pl ("Węzeł Krajowy") accepts means from the national eID system (Profil Zaufany, profil osobisty in e-dowód, profil mObywatel), notified foreign eIDs, or a qualified certificate. (art. 20a ust. 1, art. 20aa ust. 1)

| | **Podpis zaufany** | **Podpis osobisty** | **Qualified signature** (kwalifikowany podpis elektroniczny) |
|---|---|---|---|
| Comes from | Profil Zaufany | e-dowód chip (Polish ID) | Commercial trust-service provider (paid) |
| Foreigner can get it | Yes, with PESEL + PZ | No (Polish ID only) (verify, ustawa o dowodach osobistych) | Yes |
| Legal effect | Equal to a handwritten signature in dealings with public bodies, unless a law says otherwise | Used with public bodies (verify scope) | Equal to handwritten signature EU-wide (eIDAS) (verify) |
| Where to sign | podpis.gov.pl / in the e-service; mObywatel "Podpisz dokument" | mObywatel "Podpisz dokument" (needs e-dowód + PIN2) | Provider's software; also in mObywatel (zał. 40) |
| Basis | art. 3 pkt 14a, art. 20ae | art. 20aa ust. 3; regulamin zał. 27 §3 | art. 20a ust. 1 pkt 3 |

Default for a foreigner: **Profil Zaufany + podpis zaufany**. Mention a qualified signature only for private-law contracts or authorities that refuse PZ.

## 6. Security

- Open only `pz.gov.pl`, `login.gov.pl`, `mobywatel.gov.pl`, `gov.pl`, typed by hand. Check the full host name and the padlock. (pz-security; `pl-gov-basics` §8)
- **Never share** login, password, SMS code, push approval or bank credentials with anyone, including Claude. Read every SMS: it says what you are approving. (pz-security)
- No links from SMS/e-mail to "confirm your profile" or "unlock PESEL". Officials never ask for codes.
- Lost phone: block the SIM at the operator at once. (pz-security) Suspected misuse of login: report it via the PZ contact page.
- After a data leak: restrict the PESEL (§2c) and check its verification history (art. 23l).
- Unique password, 12+ characters with upper/lower case, digit, special character. (pz-security)

## 7. Output

End with a short status block:
- PESEL: assigned (notice filed?) / application pending at <gmina>.
- PESEL restriction: on / off / temporarily lifted until <time>.
- Profil Zaufany: method, confirmed on <date>, **expires on <date + 3 years>**, reminder set 1 month before.
- Login means usable on login.gov.pl; phone number verified (foreign?).
- e-Doręczenia box: exists? → `pl-check-box`.
- Next step and which `pl-*` skill to use.

## 8. Hard rules

- Claude **never** types passwords, PINs, SMS/push codes, bank logins or PESEL-restriction confirmations. It navigates, explains, and waits.
- The user signs the PESEL form by hand and goes in person; the user clicks the PZ / restriction confirmations.
- Never promise mObywatel app features to a non-Polish citizen without checking the current terms.
- Never invent the legal basis for a PESEL application: get it from the office that requires the number.
- Examples use invented data only (e.g. "Jan Przykładowy", a PESEL the user makes up).
- Official sites only; quote the source URL in the case log.
