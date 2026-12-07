---
name: pl-check-box
description: Set up, check and use a Polish e-Doręczenia (e-delivery) mailbox for a foreigner - create the personal box (AE:PL-… address), read new official letters, find an authority's official e-Doręczenia address, send a signed letter, and download/file the potwierdzenie wysłania / otrzymania proofs. Use when the user says "check my box", "e-Doręczenia", "did the office answer", or needs to send a letter to a Polish authority electronically.
metadata:
  version: "1.0.0"
  last-verified: "2026-12-05"
  review-after: "2027-06-05"
---

# e-Doręczenia mailbox: set up, check, send, collect proofs

> **Verified 2026-12-05** · review after 2027-06-05 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.


Read `pl-gov-basics` first for the shared rules.

## Why it matters

- Since 2025/2026 many gov.pl e-services **require** an e-Doręczenia box. Example: zameldowanie online goes only through e-Doręczenia from 1.01.2026.
- Authorities reply to that box.
- **A letter counts as delivered 14 days after it arrives, even if nobody opens it** (fikcja doręczenia). Decisions and summons can start legal deadlines without the user noticing. Check the box regularly.

## A. Check whether a box exists / create one

1. Go to https://edoreczenia.gov.pl and have the user log in (login.gov.pl, Profil Zaufany).
2. If there is no personal box:
   - Choose "Załóż skrzynkę osobistą" (create a personal box).
   - The application is signed with Profil Zaufany. The user signs.
   - Save the application XML/PDF to `documents/2_submissions/NN_e-Doreczenia_box_<date>/`.
3. Activation can take minutes to a day.
4. Record in the case log: the address `AE:PL-xxxxx-xxxxx-xxxxx-xx`, the activation date, and the e-mail used for notifications.
5. Tell the user to turn on e-mail notifications. They are on by default for the login e-mail.

## B. Check the box (routine)

1. Open the mailbox and list **Odebrane** (received). For each new item, note:
   - the sender,
   - the subject,
   - the date received (data otrzymania),
   - the delivery date / 14-day fiction date.
2. Open each item. Summarise it in the user's language:
   - What the authority wants.
   - **The deadline, counted from the delivery date.**
   - What to do next.
3. Download the letter, its attachments and its proof (potwierdzenie otrzymania). Save them to the case folder of that authority, e.g. `documents/2_submissions/NN_voivode_<topic>_<date>/received/`.
4. Check **Wysłane** (sent): every sent item should have a "Potwierdzenie wysłania" and, later, a "Potwierdzenie otrzymania". Download any proofs that are missing.
5. Update the case log: a received/sent table with message IDs (`PPSA-E-…`).

## C. Find the right recipient address (critical)

- The address must be the **authority's official** e-Doręczenia address. Find it in one of these places:
  1. The authority's own website: contact page / "e-Doręczenia" / BIP.
  2. The recipient search in the mailbox (Baza Adresów Elektronicznych).
- Never take an address from a forum or a third-party site.
- The name must match exactly (e.g. "DOLNOŚLĄSKI URZĄD WOJEWÓDZKI WE WROCŁAWIU").
- If you find several boxes, e.g. one per department, ask the user which one to use, or use the one the authority names for its department.
- Record the address and the URL you found it on in the case log.

## D. Send a letter

1. Draft the letter (pismo) in Polish. If useful, add a copy in the user's language for them only; that copy is not sent. The letter contains:
   - the sender's full data: name, PESEL, address, residence card no., e-Doręczenia address,
   - the recipient,
   - the subject,
   - the legal basis if known (verified),
   - the facts with dates,
   - the attachments list,
   - the place and date.
2. Convert it to PDF. The user signs it with Profil Zaufany (PAdES, at podpis.gov.pl), which produces `…-sig.pdf`.
3. Create the message:
   - recipient address,
   - subject,
   - a short body ("W załączeniu przesyłam …", attached please find …),
   - attach the signed PDF and the evidence (termination letter, card copy, etc.).
4. **Show the user the full message (recipient, subject, body, attachments) and wait for them to press "Wyślij" (send).**
5. After sending, download into `proofs/`:
   - potwierdzenie wysłania (proof of sending),
   - potwierdzenie otrzymania (proof of receipt; usually seconds later),
   - the technical-proof ZIP if offered.
6. Save the sent attachments into `sent/` and drafts into `drafts/`.
7. Log the send time, the delivery time and the message ID.

## Output

End with a short status block:
- the box address,
- unread items and their deadlines,
- items still waiting for a reply,
- next check date.
