# KRB: unemployed registration on praca.gov.pl (field notes)

These notes reflect the praca.gov.pl KRB form as of late 2026, under the 2025 labour-market act. The portal changes; re-read every screen.

## Before you start

- **The user must have:**
  - a praca.gov.pl account (created through login.gov.pl),
  - Profil Zaufany,
  - an IBAN, which **the user types themselves**.
- **Scans as PDF, each under 4 MB** (portal limits: 4 MB per file, 24 MB total, 80 files):
  - diploma + sworn Polish translation,
  - termination letter, świadectwo pracy, ZUS contribution report,
  - previous employers' certificates (translated if not Polish/English),
  - driving licence or other licences,
  - residence card.
- **Data to have ready:**
  - work history with exact dates,
  - languages with levels (certificates are optional),
  - skills,
  - family members (name, date of birth, PESEL),
  - tax office (urząd skarbowy) and NFZ branch.

## Steps

1. **Wybór adresata:** the PUP for the place of residence.
2. **Ankieta** (declarations): read every question to the user. Typical answers for a dismissed employee:
   - not employed, ready to work full-time,
   - no business, no pension,
   - not a student.
   - For foreigners: tick "cudzoziemiec" and choose the legal basis matching the permit (e.g. Blue Card = zezwolenie na pobyt czasowy, art. 127).
3. **Dane osobowe:** personal data.
   - Address of residence. If there is no meldunek, the meldunek attachment can be skipped.
   - Marital status, number of children, tax office, NFZ branch.
   - **"Nr rachunku": the user types the IBAN.**
4. **Dane szczegółowe** tabs:
   - **Wykształcenie:** education. The school name is from a dictionary; foreign universities are usually missing, so leave it blank and attach the diploma.
   - **Zawody:** professions. Dictionary values only, e.g. "Specjalista do spraw marketingu" or "Analityk danych".
   - **Języki:** languages. CEFR level; the certificate is optional.
   - **Uprawnienia:** licences. Add one (e.g. "Prawo jazdy kat. B") or tick "Brak uprawnień".
   - **Szkolenia, Umiejętności:** courses and skills. Skills are dictionary based; pick the closest values.
   - **Niepełnosprawność:** disability. Follows the survey answer ("Brak niepełnosprawności").
   - **Ostatni pracodawca:** last employer.
     - Use the legal name and the **registered seat** (from KRS), even if the user worked in another city's office.
     - Fill in the dates, contract type and termination reason.
     - Attach: termination letter, ZUS report, świadectwo pracy.
   - **Pozostałe okresy:** earlier jobs. Foreign localities aren't in the dictionary, so leave the locality empty and add the country in the name, e.g. "Example Ltd (Indie)".
   - **Rodzina:** family members.
     - A spouse can be added with "zgłoś do ubezpieczenia" (add to insurance) if they have no insurance of their own.
     - Unsure? Leave it unticked. It can be added later by a letter to the PUP.
   - **Oczekiwania:** expected job(s).
5. **Dane dodatkowe:** additional yes/no questions (company board member, parental leave, prison, health contraindications, farm land). These are usually all NIE.
6. **Załączniki:** attachments. Extra attachments go here (e.g. the residence card).
7. **Dane kontaktowe:** contact data and consents. Market research and EURES are optional; default to "nie wyrażam zgody" (no consent) unless the user wants them.
8. **Prawa i obowiązki:** rights and duties. **The user ticks "Zapoznałem się" (I have read this).**
9. **Podgląd wniosku:** preview. Read the generated document back to the user. **The user ticks both "Akceptuję powyższe oświadczenie" declarations**, which are made under criminal liability (art. 233 KK).
10. **Weryfikacja klienta:** client verification.
    - The user chooses "Podpisz … profilem zaufanym i wyślij" (sign with Profil Zaufany and send).
    - They complete pz.gov.pl and are returned to "Podsumowanie" (summary): "Dokument został wysłany" (the document was sent).

## After

- **Proofs:** Sprawy → Dokumenty wysłane shows the KRB. Export the signed document into `documents/2_submissions/NN_labour_office_KRB_<date>/`.
- **UPO / the office's confirmation** arrives later in the "Skrzynka odbiorcza" (inbox). Check again and file it.
- **Log:** the submission time and every decision taken in the form.

## Autocomplete technique (Angular Material)

- Focus the input with `document.getElementById(id).focus()`, then use a real keyboard `type`. Wait about 2 s, then click the matching `mat-option`.
- New list entry: click the visible button whose aria-label starts with "Nowy". Save it with the visible "OK" button.
- Next step: use the button whose aria-label is "Dalej krok <name>".
