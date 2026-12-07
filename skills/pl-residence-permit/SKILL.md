---
name: pl-residence-permit
description: Guide a non-EU foreigner in Poland through a temporary residence permit (zezwolenie na pobyt czasowy) - work / single permit, EU Blue Card, business, studies, family - filed electronically in MOS (Moduł Obsługi Spraw, mos.cudzoziemcy.gov.pl). Covers when to apply (by the last day of legal stay), legal stay during the case (zaświadczenie in MOS, formerly the stamp / stempel), the MOS account, employer's annex (załącznik nr 1), signing with Profil Zaufany or a qualified signature, fees, the fingerprint visit at the voivode office, summons (wezwanie) and deadlines, the decision, appeal to the Szef UdSC, picking up the residence card (karta pobytu), and duties while the permit is valid (job loss, change of employer, address, card replacement). Use on "karta pobytu", "MOS", "stempel", "pobyt czasowy", "residence permit", "Blue Card renewal", "my card expires", "wezwanie from urząd wojewódzki", "odwołanie", "pobyt stały / rezydent długoterminowy UE" (pointers only).
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-03-07"
  sources: "foreigners-act,foreigners-act-mos-amendment-2025,mos-go-live-notice-2026,stamp-duty-act,kpa,mos-start-page,mos-single-permit-page,mos-blue-card-page,mos-residence-card-page,mos-common-mistakes-page"
---

# Temporary residence permit in Poland (MOS, karta pobytu)

> **Verified 2026-12-07** · review after 2027-03-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

Read `pl-gov-basics` first (who does what, case folder, browser tips). Job loss / new job: `pl-notify-job-change`. Meldunek: `pl-register-address`. Sending letters by e-Doręczenia: `pl-check-box`. Quotes and article references: `sources/verification/pl-residence-permit.md` (repo).

## 0. Sources of truth

| What | Where |
|---|---|
| The law | Ustawa z 12 grudnia 2013 r. o cudzoziemcach ("u.c."): consolidated text Dz.U. 2025 poz. 1079, **plus** Dz.U. 2025 poz. 1794 (MOS reform) and 2026 poz. 203. Check ELI `DU/2013/1650` for newer changes. |
| MOS go-live | M.P. 2026 poz. 370: the MOS-only rules (art. 105–106l, 108 ust. 1 pkt 1 and ust. 3–10, 112a, 248 …) apply **from 27 April 2026**. Cases started before that date continue under the old rules (art. 12 of the 2025 amendment), e.g. stamp in the passport. |
| Fees | Ustawa o opłacie skarbowej, annex part III (consolidated Dz.U. 2026 poz. 1395). Card fee: MOS pages (regulation of 26 July 2022). |
| Procedure | Kodeks postępowania administracyjnego ("k.p.a."), Dz.U. 2025 poz. 1691. |
| Practice, checklists | mos.cudzoziemcy.gov.pl ("Jak zacząć?", permit pages, "Najczęściej popełniane błędy"); the competent voivode office's own site (fee accounts, contact). |

MOS pages say they are "nie stanowi źródła prawa": when the page and the act differ, follow the act and tell the user (e.g. MOS says "15 dni" for job-loss notices; the act says **15 dni roboczych**).

## 1. Intake (ask, don't assume; store in CASE_LOG.md)

1. Citizenship (non-EU/EFTA? EU citizens don't use this procedure). Where the user is **now** (the MOS application can only be filed **from inside Poland**).
2. Current basis of stay and its **last day**: visa (type, issuing state), visa-free 90/180, current karta pobytu (type, voivode, expiry), or a pending case (zaświadczenie / stamp).
3. Purpose: job (one or more employers), highly qualified job (Blue Card), management board member / prokurent, own business, studies, research, family of a foreigner or of a Polish citizen, other.
4. For work: employer name, contract type and length, gross pay, working time, position; the employer's **e-mail** for the annex and whether the signatory has Profil Zaufany / a qualified signature.
5. Profil Zaufany (or qualified signature) in the user's own name; access to login.gov.pl.
6. Passport validity (scan of **all pages** needed), a recent photo, address where the user really lives (+ meldunek), e-mail.
7. Family members in Poland and their status; any criminal cases, fines, return decisions (the form asks; see §3 step 4).
8. For Blue Card: total time on a Blue Card (2 years matter, §6).

## 2. Which permit, when to apply, legal stay during the case

**Deadline:** the application must be filed **no later than the last day of legal stay** (art. 105 ust. 1). Start early: the employer's annex and the user's signature both have to be ready inside MOS. If MOS itself fails on the last day, file by the **3rd working day** after the fault is fixed; it counts as filed on the first day of the fault (art. 225c ust. 1). Save the UdSC notice of the outage.

| Purpose | Basis (u.c.) | Annex in MOS | Stamp duty |
|---|---|---|---|
| Work (single permit, pobyt czasowy i praca) | art. 114 ust. 1 / 1a | **Załącznik nr 1** by the employer (art. 106 ust. 2) | 440 zł |
| Highly qualified work (EU Blue Card) | art. 127 | Załącznik nr 1 (employer) + qualifications annex (user, art. 106 ust. 4) | 440 zł |
| Board member / prokurent of own company | art. 126 / 142 | Załącznik nr 1 (art. 106 ust. 2) | 340 zł |
| Studies | art. 144 | annex by the university (art. 106 ust. 7) | 340 zł |
| Family member (foreigner already in Poland) | art. 159 / 160 | none | 340 zł (art. 160 pkt 4–6: exempt, verify) |

- Blue Card key conditions (art. 127): contract ≥ 6 months; higher professional qualifications (or the regulated-profession requirements); health insurance; annual gross pay ≥ **150 %** of the previous year's average national wage. MOS gives the 2026 threshold as 160 264,08 zł/year (verify for the year of filing).
- Single permit: pay not below comparable workers' pay and not below the minimum wage (art. 114 ust. 1 pkt 4–5).
- Permit length: up to **3 years** (art. 98 ust. 2); Blue Card: work period + 3 months, max 3 years (art. 128).
- **Not in MOS (paper, by someone else):** intra-corporate transferee (art. 139a, 139o: the host entity files) and family reunification when the family member is still abroad (art. 159 ust. 1, 160 pkt 1, 3, 4, 6: the family member in Poland files) (art. 106k, 106l).
- **Legal stay during the case:** if the deadline was kept and formal defects are absent or fixed in time, the stay is legal **from filing until the decision becomes final** (art. 108 ust. 1 pkt 2). Not while the case is suspended at the user's request (art. 108 ust. 2).
  - Proof: a free **zaświadczenie potwierdzające złożenie wniosku**, delivered in MOS (art. 108 ust. 1 pkt 1, ust. 5–6). It replaced the passport **stamp** (stempel) for applications filed from 27 April 2026.
  - It is **not** a Schengen travel document: the user may go to the home country, but needs a visa or visa-free entry to come back (MOS permit pages). Warn before any trip.
  - Work during the case: allowed if the user had the right to work immediately before filing (employment-of-foreigners act art. 3 ust. 1 pkt 18, as amended; verify for the case).

## 3. MOS application, step by step (hand-offs marked **USER**)

MOS info pages: mos.cudzoziemcy.gov.pl; the account and forms run under `wnioskimos.cudzoziemcy.gov.pl`. Check the full host name (pl-gov-basics §8).

1. **Account (USER).** The adult foreigner creates their own MOS account and logs in through login.gov.pl (art. 225b ust. 1–2). A proxy (pełnomocnik) may **not** use or create the account, may only sit next to the user (MOS "Jak zacząć?"). The voivode must help with account setup and filing if asked (art. 225b ust. 4, 106d ust. 7).
2. **Choose the form.** From the MOS start page: "Krok 3. Złóż wniosek online" → "Zezwolenie na pobyt czasowy" (MOS permit pages). Pick the **purpose** carefully: the office won't change it for the user (MOS common mistakes).
3. **Fill in Polish** (art. 8 ust. 1). Claude may fill fields with the user watching, using pl-gov-basics §5. Data: identity, passport, **real** address of stay (not just a mailing address), family in Poland, previous stays, travel in the last 5 years, means, health insurance, purpose, justification (art. 106 ust. 1). MOS lets you save and return before sending.
4. **Criminal records section:** list every non-expunged conviction, including suspended sentences and penalty orders, and pending cases (e.g. unpaid tickets) (MOS common mistakes). The final statement is made under criminal liability (art. 106 ust. 8). **USER** confirms it.
5. **Employer / university annex.** Enter the recipient's e-mail and click "Dodaj", then "Zapisz wniosek i prześlij formularz pracodawcy". The employer gets a link, fills **załącznik nr 1**, signs it (Profil Zaufany, podpis osobisty or qualified signature) and sends it in MOS (art. 106c ust. 3, 106d ust. 4). Status in "Moje dokumenty": "Oczekuje na wypełnienie załącznika przez pracodawcę", later "Wniosek możliwy do podpisu i wysłania". Draft a short reminder e-mail to HR; the user sends it.
6. **Attachments** (art. 106d ust. 1–2): photo (JPG, colour, ≤ 6 months old, ≥ 684×883 px, ≤ 2,5 MB), scan of **all** passport pages in one PDF incl. cover, proof of stamp duty and proof of the card fee (two separate files), optional supporting documents (each a separate JPG/PDF). See §4.
7. **Summary.** Read back the whole form (`get_page_text`) and show a table of every value plus the attachment list. Fix errors now: after sending, corrections are only possible by hand on a printout at the office visit or as the summons says (MOS "Jak zacząć?").
8. **Sign and send (USER).** The adult applicant signs with **podpis zaufany or a qualified electronic signature** (art. 106d ust. 3); podpis osobisty only when a parent/guardian files for a minor (MOS). Nobody else may sign for an adult.
9. **Proof.** The application counts as filed only when it is signed **and** the **UPO** (urzędowe poświadczenie odbioru) is received (art. 106d ust. 5–6). Download the UPO and the sent PDF to `documents/2_submissions/NN_voivode_pobyt-czasowy_<date>/proofs/`. No UPO = not filed.
10. **Unsigned drafts** are deleted from MOS 45 days after the last action (art. 225h). Paper or e-mail applications are left unexamined (art. 106c ust. 5).

## 4. Fees and attachments checklist

| Item | Amount / format | Paid to / how | Source |
|---|---|---|---|
| Stamp duty, single permit (art. 114) / Blue Card (art. 127, 137a) | **440 zł** | City hall (prezydent miasta) of the **voivode's seat**, its account or cash desk; account on the voivode office's site | opł. skarb. annex III pkt 2b; MOS |
| Stamp duty, other temporary permits | **340 zł** (exemptions in col. 4, e.g. art. 160 pkt 4–6, 176) | same | annex III pkt 2 |
| Change of single permit (art. 120) | 220 zł | same | annex III pkt 2d |
| Residence card fee | **100 zł** (50 % relief e.g. for under-16s, students, hardship: art. 237) | Voivode office that grants the permit | MOS; u.c. art. 235, 237 |
| Power of attorney, if a proxy acts | stamp duty (verify amount) | city hall | MOS |
| Photo | JPG, see §3 step 6 | upload | MOS |
| Passport | PDF of all pages; original shown at the visit | upload + visit | art. 106a, 106d ust. 1 pkt 3, 106e |
| Załącznik nr 1 | in MOS, signed by employer | employer | art. 106 ust. 2, 106d ust. 4 |
| Supporting documents | foreign-language ones with **sworn translation** (art. 8 ust. 2); originals or certified copies on request (art. 106f) | upload now or on summons | u.c.; MOS |

- Stamp duty is due **when the application is filed** (opł. skarb. art. 6 ust. 1 pkt 3, ust. 2). If missing, the voivode sets 7–14 days to pay, otherwise the application is returned (k.p.a. art. 261 § 1–2).
- Since 5 March 2026 the duty is **not refunded** after a refusal or discontinuance (art. 113c).
- **USER** makes every payment. Claude shows the account from the voivode office's own page and the transfer title, never types bank data.

## 5. After filing

1. **Fingerprint visit.** The voivode summons the user to appear in person, at least **7 days** after delivery of the summons, to show the passport, give fingerprints and a signature specimen (art. 106e ust. 1). Exceptions: children under 6, medical certificate ≤ 3 months old (art. 106b ust. 2–3, 106h). **Missing the visit or not giving fingerprints/signature = the case is discontinued** (art. 106i ust. 1). Book it in the calendar with the address from the summons.
2. **Wezwanie (summons) to complete the file.** Read each one fully and list: what, how (post, office, at the visit), deadline.
   - Documents confirming the conditions: at least **14 days** (art. 106f); scans already sent → originals.
   - Formal defects: at least 7 days, else left unexamined (k.p.a. art. 64 § 2).
   - Stamp duty: 7–14 days, else returned (k.p.a. art. 261).
   - These can arrive together with the visit summons (art. 106e ust. 2). Draft a cover letter, the user signs and sends; file proofs. If more time is needed, ask **before** the deadline (verify locally how).
   - Moving? Tell the office the new address, or letters to the old one count as delivered (k.p.a. art. 41). Leaving Poland during the case: appoint a proxy for service in Poland (MOS).
3. **Decision time.** 60 days, counted from the last of: complete application, or documents delivered / the art. 106f deadline passed (art. 112a ust. 1–2). If it drags on, the user may file a **ponaglenie** (k.p.a. art. 37) to the higher authority via the voivode (Szef UdSC, verify). Further case handling is not electronic in MOS yet (MOS FAQ): watch post, e-Doręczenia and e-mail.
4. **Refusal → appeal (odwołanie).** Within **14 days of delivery** (k.p.a. art. 129 § 2), in writing, to the **Szef Urzędu do Spraw Cudzoziemców via the voivode** who decided (k.p.a. art. 129 § 1): post, the office's filing desk, or the voivode's e-Doręczenia address. Not via MOS (MOS has a template under "Pozostałe wnioski"). Content: who, which decision (date, case number), what is requested, why. Appeal decided in 90 days (art. 112a ust. 4). Missed deadline: request reinstatement within 7 days of the obstacle ending, with the appeal attached (k.p.a. art. 58).
5. **Leaving after a final refusal.** 30 days from the day it became final (or from delivery of the Szef UdSC decision); that period counts as legal stay (art. 299 ust. 6–7). A new application in that period is not examined (MOS).
6. **Residence card (karta pobytu).** The first card is issued ex officio (art. 229 ust. 2) after the 100 zł fee (art. 235). The office tells the user when it is ready (MOS). Pickup **in person**, showing a valid passport (art. 248 ust. 1, 4); check the data on the reader (art. 248 ust. 3). The card is valid for the permit period (art. 243 ust. 1 pkt 1) and allows travel in Schengen 90/180 days with the passport (MOS).

## 6. Duties while the permit is valid

| Event | Duty | Deadline | Basis |
|---|---|---|---|
| Purpose of stay ended (any temporary permit) | written notice to the voivode who granted it | 15 working days | art. 113 |
| Job loss, single permit | written notice (or apply for a change instead) | 15 working days | art. 121 ust. 1, 3 |
| Job loss, Blue Card | written notice | 15 working days | art. 134 ust. 1 |
| New employer, Blue Card | written notice | 15 working days | art. 134 ust. 2 pkt 1 |
| New employer / other position / lower pay / other contract type, single permit | **application to change** the permit (paper form, art. 120a ust. 1; voivode of current stay; 220 zł) **before** working on new terms | before the change | art. 120, 122; MOS |
| Address / data on the card change | apply to replace the card | 14 days | art. 241 pkt 1, 230 ust. 1 |
| Card lost or damaged | report on the form | 3 days (MOS; verify article) | MOS |

- Job loss → use **`pl-notify-job-change`** (letter, e-Doręczenia, KRB). Protection: single permit not revoked for 30 days after job loss if notified, once per permit (art. 123); Blue Card: 3 months without work (< 2 years on the Blue Card) or 6 months (≥ 2 years) (art. 133 ust. 2), provided the notice was given (art. 133 ust. 1 pkt 4, ust. 1a).
- Employer-side changes (seat/name, transfer of the workplace, more hours with proportional pay, new job title, civil contract → employment contract) need **no** change of a single permit; the **employer** notifies within 15 working days (art. 119).
- Next permit: file a new MOS application before the current one expires (§2). A new permit ends the old one (art. 102).
- Permanent residence (art. 195) or EU long-term resident (art. 211: 5 years legal, uninterrupted stay, income, insurance, Polish B1) are also filed in MOS. Pointers only: open the MOS pages and verify.

## 7. Output for the user

1. Timeline table: last day of legal stay, filing date + UPO, zaświadczenie, visit date, each summons with its deadline, decision, appeal deadline, card pickup.
2. Checklist (§4) with status per item and the file path of each proof.
3. Open items with dates and reminders in `CASE_LOG.md`, e.g. "visit 2027-01-14 10:00, bring passport" (invented example).
4. Footer in drafts: "Rules as of 2026-12-07".

## 8. Hard rules

- The **user** creates the MOS account, logs in, signs (Profil Zaufany / qualified signature), ticks the declarations, pays, and sends. Claude never handles passwords, SMS codes, card or bank numbers (pl-gov-basics §1).
- Never send a MOS application without a full read-back summary and a clear "yes".
- Never invent a deadline: summons deadlines come from the summons itself. Count k.p.a. deadlines from **delivery**.
- Never advise travel abroad on a zaświadczenie / stamp without the return-entry warning (§2).
- Don't guess the competent voivode: it is the one for the place of stay when applying (art. 104 ust. 1) and the **issuing** one for notices (art. 113, 121, 134).
- Use only official domains (`*.gov.pl`, `uw.gov.pl` sites, `mos.cudzoziemcy.gov.pl`, `wnioskimos.cudzoziemcy.gov.pl`); fee accounts only from the voivode office's own page.
- Unclear legal situation (illegal stay, return decision, refused before, art. 99/100 grounds)? Stop and point to the voivode office infoline, the MOS contact form or a lawyer.
