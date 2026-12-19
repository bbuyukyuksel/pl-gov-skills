---
name: pl-start-here
description: Entry point for anyone dealing with Polish administration - Polish citizens, EU/EFTA citizens, Ukrainians under the special act, and other foreigners (work permit, Blue Card, student, family member). Builds a short profile once (citizenship group, residence title, work form, family, what happened), then routes to the right pl-* skills in the right order and warns about the first deadlines. Use when the user's question is broad or unclear ("I just moved to Poland", "I lost my job", "what do I need to do", "I'm starting a new job", "I'm leaving Poland", "help me with Polish bureaucracy") or before the first task in a new case.
metadata:
  version: "1.1.0"
  last-verified: "2026-12-07"
  review-after: "2027-06-07"
---

# Start here: who are you, and what happened?

> **Verified 2026-12-07** · review after 2027-06-07 · laws and portals change: run the freshness check in `pl-gov-basics` §6 before relying on this. Answer in the user's language.

This skill only **asks and routes**. Rules live in the skills it points to. Read `pl-gov-basics` first (who does what, privacy, safety).

## 1. Profile (ask once, store in the case log; skip what is already there)

| Question | Why it changes the route |
|---|---|
| **Citizenship group:** Polish · EU/EEA/Swiss · Ukrainian with the special-act status (UKR) · other non-EU | deadlines differ (meldunek: 4th day for non-EU foreigners, 30th day for EU citizens and Poles), some e-services are closed to non-EU users, residence permits only matter for non-EU |
| **Residence title** (non-EU only): temporary permit (work, Blue Card, family, studies, business…), permanent / EU long-term resident, visa, visa-free stay, a pending case with a stamp in the passport, UKR status | job change duties, how long the user may stay, what to renew and when |
| **Work form:** employee (umowa o pracę) · civil contract (zlecenie / o dzieło) · sole proprietorship (JDG) · student · registered unemployed · not working | ZUS, health insurance, taxes, sick pay |
| **Family in Poland:** spouse, children (ages) | health insurance for family members, child benefits, joint tax filing |
| **Digital access:** PESEL? Profil Zaufany? e-Doręczenia mailbox? | nearly every online route needs them |
| **What happened / what is needed**, and **by when** | picks the route below |

Never ask for document numbers, PESEL or addresses here; the specific skill asks only for what it needs, and they stay in the case folder.

## 2. Route by situation

| Situation | Skills, in order | First deadline to mention |
|---|---|---|
| **Just arrived** | `pl-register-address` → `pl-digital-identity` → `pl-check-box` → `pl-check-health-insurance` → (non-EU) `pl-residence-permit` | meldunek: 4th day (non-EU) / 30th day (EU) after arriving at the address |
| **Lost or ending a job** | `pl-notify-job-change` (voivode notice for permit holders, labour office) → `pl-check-health-insurance` → `pl-check-zus` → `pl-check-ppk` → later `pl-check-tax-office` | permit holders: notice to the voivode (see the skill); labour-office registration quickly, health cover ends ~30 days after insurance |
| **New job** | `pl-notify-job-change` (section B) → (non-EU) `pl-residence-permit` (does the permit cover the new job?) → `pl-check-ppk` | labour office: 7 days to report the job if registered |
| **Residence permit expiring / new permit** | `pl-residence-permit` | apply before the legal stay ends |
| **Tax season (15 Feb – 30 Apr)** | `pl-check-tax-office` (PIT-11 review) → `pl-file-pit37` → `pl-report-extra-income` (PIT-38, foreign income) | 30 April |
| **Sick or caring for a sick child** | `pl-sick-leave` | unemployed: tell the labour office within 2 days |
| **Children: benefits** | `pl-family-benefits` | benefit periods and application windows in the skill |
| **Starting a business / B2B** | (non-EU) check the residence title first in `pl-start-business` → `pl-digital-identity` | tax-form choice deadline in the skill |
| **Doctor: LEK exam (apply, check, result)** | `pl-lek-exam` → `pl-deadlines` | application: 30 November (February session) / 15 July (September session) |
| **Moving flat** | `pl-register-address` (wymeldowanie + zameldowanie) → tell the labour office / voivode if relevant | as above |
| **Leaving Poland** | `pl-register-address` (wymeldowanie) → `pl-check-ppk` (section E) → `pl-check-zus` → next year's tax return | before leaving |
| **Lots of dates to keep track of** | `pl-deadlines` (one calendar for the case) | |
| **Letters from offices piling up** | `pl-check-box` | a letter counts as delivered 14 days after it arrives |

If a needed skill is missing, say so, help with `pl-gov-basics` (verify on official sources), and suggest opening an issue (no personal data).

## 3. Output

1. Profile block in `CASE_LOG.md` (no document numbers).
2. A numbered plan: skill, goal, deadline, status. Start the first item only after the user agrees.
3. Offer `pl-deadlines` to put the dates into a calendar file.

## 4. Hard rules

- Don't guess the residence title or the deadlines: ask, or read the document with the user's permission.
- One profile per person; spouses get separate profiles (shared case folder is fine).
- Ukrainian special-act status and refugee/asylum cases change often and have their own rules: point to official sources (gov.pl, the voivode office, UdSC) and say clearly that these skills don't cover them in depth.
