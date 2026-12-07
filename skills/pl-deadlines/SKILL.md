---
name: pl-deadlines
description: Build and maintain one calendar of the user's Polish administrative deadlines for a case - collects dated obligations from the other pl-* skills and from letters/decisions in the case folder (meldunek, voivode notices, labour-office duties, health insurance gaps, permit expiry, tax dates, benefit periods, e-Doręczenia delivery fiction), computes the due dates with the rules for counting Polish deadlines, and writes an .ics file the user can import into their calendar. Use on "what are my deadlines", "remind me", "calendar", "terminy", "when do I have to", or at the end of any pl-* task that produced a date.
metadata:
  version: "1.0.0"
  last-verified: "2026-12-07"
  review-after: "2027-06-07"
  sources: "kpa,tax-ordinance,holidays-act"
---

# Deadlines: one calendar for the case

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

This skill doesn't hold the rules: each deadline comes **from the skill that verified it** (with its article) or from the **letter or decision** itself. If a source is missing, the entry is marked "to verify" and not presented as fact.

## 1. Collect

1. Read `CASE_LOG.md` and the case folder: `documents/2_submissions/*/received/` (decisions, summons: wezwanie), e-Doręczenia proofs, the residence card's validity, employment end date, registration dates.
2. Ask the active skills for their dates. Typical entries (rules as stated in those skills, check them there):

| Event | Rule (source skill) |
|---|---|
| arrived at a new address | meldunek: non-EU 4th day, EU/PL 30th day (`pl-register-address`, art. 41/27 ustawy o ewidencji ludności) |
| job ended (permit holder) | notice to the voivode (`pl-notify-job-change`, check the current rule for the permit type) |
| registered as unemployed | report changes and anything ending the status: 7 days; sick leave: tell within 2 days, deliver within 7 (`pl-notify-job-change`) |
| insurance title ended | health cover ~30 days after it ends (`pl-check-health-insurance`) |
| świadectwo pracy received | correction request within 14 days of receipt (`pl-notify-job-change`) |
| e-Doręczenia letter arrived | counts as delivered after 14 days even if unopened (`pl-check-box`); the letter's own deadline then runs |
| summons / wezwanie | the period stated in the letter, counted from delivery |
| residence card / visa validity | apply before the legal stay ends (`pl-residence-permit`) |
| tax year | PIT-11 by end of February; returns 15 Feb – 30 Apr (`pl-check-tax-office`, `pl-file-pit37`, `pl-report-extra-income`) |
| benefit periods | as stated in `pl-family-benefits` |

## 2. Count correctly (Polish rules)

- **Days** (Kodeks postępowania administracyjnego, KPA, art. 57 § 1; Ordynacja podatkowa art. 12 § 1): the day of the event is **not** counted; the period ends when the last day ends.
- **Weeks** (KPA art. 57 § 2; Ordynacja art. 12 § 2): end on the same weekday as the start day. **Months** (§ 3 in both): end on the same day number; if the month has no such day, on its last day. **Years** (KPA § 3a; Ordynacja § 4): same date; if it doesn't exist (29 Feb), the day before.
- **Saturday or a public holiday** as the last day: the deadline moves to the next day that is neither (KPA art. 57 § 4; Ordynacja art. 12 § 5, unless a tax act says otherwise). Sundays are public holidays.
- **"Working days"** (dni robocze) exclude Saturdays, Sundays and public holidays.
- **In time if, before the end of the last day,** the letter was sent to the authority's e-Doręczenia address **and the sender got the proof of receipt**, or posted at a Polish post office of the designated operator (Poczta Polska) (KPA art. 57 § 5; Ordynacja art. 12 § 6). Other couriers don't count.
- Civil and labour law count days from the day after the event too (Kodeks cywilny art. 111 § 2), but their weekend/holiday rule is worded differently. Whenever the counting is unclear, mark it and use the **earlier** date.

Public holidays (ustawa o dniach wolnych od pracy, art. 1, consolidated text Dz.U. 2025 poz. 296): all Sundays; 1 and 6 January, Easter Sunday and Monday, 1 and 3 May, Pentecost Sunday, Corpus Christi, 15 August, 1 and 11 November, **24 December**, 25 and 26 December.

## 3. Build the calendar

1. Write `documents/3_ready_packages/deadlines.csv` with columns: `date,title,source,notes` (date `YYYY-MM-DD`, source = skill + article or the letter's file name).
2. Run `python3 skills/pl-deadlines/scripts/make_ics.py documents/3_ready_packages/deadlines.csv documents/3_ready_packages/deadlines.ics --remind 3`. It creates all-day events with a reminder N days before, no personal data beyond what is in the CSV.
3. The user imports the `.ics` into their calendar. Don't connect to calendar accounts unless the user asks and a connector exists.
4. Show a table sorted by date, with **overdue** items first.

## 4. Keep it current

- Re-run after every pl-* task that produces or changes a date, and log it.
- When a deadline is met, keep the line and add "done <date> (proof: <file>)".

## 5. Hard rules

- Never invent a deadline. Every line needs a source.
- Titles in the calendar stay neutral ("Labour office: report change"), without PESEL, case numbers or addresses.
