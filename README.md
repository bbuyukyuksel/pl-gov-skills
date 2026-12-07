<div align="center">

# 🇵🇱 pl-gov-skills

**AI agent skills that help foreigners living in Poland deal with Polish administration: correctly, with the right documents, and with proof of everything.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-blue)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Codex](https://img.shields.io/badge/OpenAI%20Codex-skills-412991)
![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-extension-4285F4)
![Copilot](https://img.shields.io/badge/GitHub%20Copilot-skills-24292F)
![Cursor](https://img.shields.io/badge/Cursor-skills-000000)
![Antigravity](https://img.shields.io/badge/Antigravity-skills-34A853)
![ChatGPT](https://img.shields.io/badge/ChatGPT-skill%20upload-10A37F)

</div>

---

Changing jobs on a work-linked permit, moving flats, waiting for a PIT-11, or wondering whether you are still insured: as a foreigner in Poland, each of these touches a different office, a different portal and a different deadline, all in Polish.

These skills turn your AI coding agent into a careful assistant for exactly that. The agent:

- 🔎 **finds the competent authority** and its **official** address (including the e-Doręczenia `AE:PL-…` box), checked on the authority's own site;
- 📄 **checks your documents** before you use them: unsigned annexes, expired leases, missing pages, translation errors;
- 🧭 **walks the gov portals with you**: praca.gov.pl, eZUS, e-Doręczenia, gov.pl, e-Urząd Skarbowy (incl. PIT-38), MojePPK;
- ✍️ **leaves every legal act to you**: you log in, sign with Profil Zaufany and press *send*; the agent never types your IBAN or passwords;
- 🗂️ **files every proof** (UPO, potwierdzenie wysłania / otrzymania) into a tidy case folder and keeps a running case log.

The skills were written from hands-on use of the real portals, so they include the practical traps the official pages don't mention: dictionary-only form fields, file-size limits, e-services closed to non-EU citizens, deemed delivery after 14 days, and more.

## Skills

| Skill | Use it when… | What it does |
|---|---|---|
| [`pl-gov-basics`](skills/pl-gov-basics/SKILL.md) | always (loaded first) | Ground rules: the human signs and sends, verify every fact on official sources, case folder and log, browser tips for Angular gov forms |
| [`pl-check-box`](skills/pl-check-box/SKILL.md) | *"check my e-Doręczenia"*, *"send a letter to the voivode"* | Create the mailbox, read letters (with the **14-day deemed-delivery** rule), find an authority's official address, send signed letters, download the proofs |
| [`pl-notify-job-change`](skills/pl-notify-job-change/SKILL.md) | *"I lost my job"*, *"I found a new job"* | Voivode notice for work-linked permits (Blue Card, single permit), unemployed registration (KRB) at the labour office, documents to request from the former employer (świadectwo pracy, payslips, PIT-11) with legal deadlines, reporting a new job. Field-by-field [KRB notes](skills/pl-notify-job-change/KRB.md) |
| [`pl-register-address`](skills/pl-register-address/SKILL.md) | *"do I have meldunek?"*, *"register my address"* | Check the PESEL register, validate the lease and annexes, merge them into one PDF, choose online or office (online is **PL/EU/EFTA only**), prepare the form, find the office |
| [`pl-check-zus`](skills/pl-check-zus/SKILL.md) | *"check my ZUS"*, *"am I insured?"* | Contribution history, insurance titles, employer deregistration (ZWUA), NFZ status, the **365 days / 18 months** benefit test, a written summary |
| [`pl-check-ppk`](skills/pl-check-ppk/SKILL.md) | *"where is my PPK?"*, *"PPK at my new job"*, *"PPK if I leave Poland"* | All PPK accounts on MojePPK via login.gov.pl (**no need to ask HR**). Also: getting into the institution's portal, PPK at a new job (opt-out, re-enrolment, transfer), tax and ZUS effects, and options when leaving Poland |
| [`pl-report-extra-income`](skills/pl-report-extra-income/SKILL.md) | *"do I declare my stocks / crypto / savings interest?"*, *"PIT-38"* | Income outside the PIT-11: PIT-38 for foreign or app brokers without PIT-8C, CFD, crypto, foreign dividends and interest. Applies the **NBP rate from the day before** (helper script), FIFO, foreign tax credit and loss / crypto-cost carry-forward, and attaches **PIT/ZG only where it applies**. Built from the MF brochure and the PIT act |
| [`pl-check-tax-office`](skills/pl-check-tax-office/SKILL.md) | *"which urząd skarbowy?"*, *"my PIT"* | Competent tax office, PIT-11s, Twój e-PIT, balance and arrears, e-US inbox |

## Install

Every tool that reads the open Agent Skills format (`SKILL.md`) works. Pick yours. Every option installs **all skills as one group**, so they can be enabled or disabled together.

<details open>
<summary><b>Claude Code</b>: plugin (recommended)</summary>

```text
/plugin marketplace add bbuyukyuksel/pl-gov-skills
/plugin install pl-gov@pl-gov-skills
```

- Enable or disable everything at once from `/plugin`, or with `claude plugin disable pl-gov@pl-gov-skills` / `claude plugin enable pl-gov@pl-gov-skills`.
- Skills show up as `pl-gov:pl-check-zus` and so on.
</details>

<details>
<summary><b>OpenAI Codex CLI</b></summary>

```bash
git clone https://github.com/bbuyukyuksel/pl-gov-skills && cd pl-gov-skills
./install.sh codex          # links into ~/.codex/skills (respects $CODEX_HOME)
```

Restart Codex. Disable everything with `./install.sh --disable codex`.
</details>

<details>
<summary><b>Gemini CLI</b></summary>

As an extension (one toggle via `gemini extensions disable pl-gov`):

```bash
gemini extensions install https://github.com/bbuyukyuksel/pl-gov-skills
```

or as plain skills: `./install.sh gemini` (links into `~/.gemini/skills`).
</details>

<details>
<summary><b>GitHub Copilot</b> (CLI, VS Code agent mode, cloud agent)</summary>

```bash
./install.sh copilot                    # personal: ~/.copilot/skills
./install.sh --project ~/my-case        # project: .claude/skills (read by Copilot) + AGENTS.md index
```
</details>

<details>
<summary><b>Cursor</b></summary>

Cursor reads skills from `~/.claude/skills`, `~/.codex/skills`, `.agents/skills` and `.cursor/skills`.
- If you already installed for Claude or Codex, you're done.
- Otherwise: `./install.sh cursor` (`~/.cursor/skills`) or `./install.sh --project ~/my-case`.
</details>

<details>
<summary><b>Google Antigravity</b></summary>

```bash
./install.sh antigravity                 # ~/.gemini/config/skills (global)
./install.sh --project ~/my-case         # workspace: .agents/skills
```

Check *Customizations* in the agent panel to see the loaded skills. Older versions used `~/.gemini/antigravity/skills`; use `--dir` if needed.
</details>

<details>
<summary><b>ChatGPT</b> / <b>claude.ai</b> (web & desktop apps)</summary>

```bash
./install.sh --zip       # builds dist/<skill>.zip, one per skill
```

- **ChatGPT:** Skills → Add → Upload, one zip per skill. Workspace admins may need to allow skill uploads.
- **claude.ai:** Settings → Capabilities → Skills → Upload.
- Upload `pl-gov-basics` too.
- The browser-driving steps need a browser-capable agent. In chat apps the skills work as guided checklists.
</details>

<details>
<summary><b>Anything else</b> (OpenCode, Aider, custom agents…)</summary>

```bash
./install.sh agents              # ~/.agents/skills (cross-tool location)
./install.sh --dir /any/path     # any folder that expects <name>/SKILL.md
./install.sh --project ~/my-case # .claude/skills + .agents/skills + a skill index in AGENTS.md
```

Agents without native skill support can just be told: *"follow AGENTS.md"*. It indexes every skill.
</details>

**`install.sh` options:**
- Default is **symlinks**, so a `git pull` updates every tool. Use `--copy` for standalone copies.
- `--disable` removes only what the script installed; `--enable` puts it back.
- With no arguments, the script installs for every agent it finds (Claude, Codex, Gemini, Copilot).

> **Avoid duplicates:** install each skill only once per tool. For example, don't use both the Claude plugin and `./install.sh claude`. Cursor already reads the Claude and Codex folders.

## Usage

Start your agent in an **empty case folder**. It will create `documents/` and a case log there. Then describe your situation in any language:

```text
My work permit is tied to my employer and my contract ends next month. Make me a checklist with deadlines.
I just signed with a new company. Who do I have to tell, and is my permit still OK?
Pull my ZUS history for the last two years and tell me if I qualify for unemployment benefit.
I moved flats. Here is the new rental agreement; can I register my address online?
Anything new in my e-Doręczenia inbox? Summarise it and list the deadlines.
Which tax office am I under, and have all my PIT-11s arrived?
I left my job last month. What should I still get from my old employer, and is my PPK money safe?
I sold some ETFs on a foreign app and earned interest on a savings vault abroad. What do I file, and how much do I owe?
```

A typical job-loss run:

```mermaid
flowchart LR
  A[Facts & documents] --> B[Voivode notice<br/>e-Doręczenia, signed]
  A --> C[KRB registration<br/>praca.gov.pl, signed]
  B --> D[(Proofs filed)]
  C --> D
  A --> E[ZUS / NFZ check]
  A --> F[Meldunek check]
  A --> H[Former employer:<br/>świadectwo, payslips, PIT-11]
  A --> I[MojePPK check]
  D --> G[Case log + dated reminders]
```

The case folder it keeps:

```text
documents/
  1_source_documents/   your originals (card, contracts, diplomas, ZUS reports)
  2_submissions/        one folder per submission: sent/ + proofs/
  3_ready_packages/     merged / compressed PDFs to reuse
  9_temp_drafts/        unsigned drafts (disposable)
CASE_LOG.md             what was done, when, message IDs, decisions, sources, next deadlines
```

For the browser steps the agent needs browser control, e.g. [Claude in Chrome](https://claude.com/chrome). Without it, the skills still work as precise, step-by-step checklists.

## Safety & privacy

- **The agent never signs, never sends without your explicit go-ahead, and never types bank numbers, passwords or SMS codes.** Declarations made under criminal liability (art. 233 KK) are ticked by you.
- **Your data stays local.** Everything is filed on your machine. This repo contains no personal data, and `.gitignore` blocks `documents/`, case logs and PDFs if you work inside a clone.
- **Not legal advice.** Polish law and portals change often; in 2025, for example, a new labour-market act replaced the 2004 one. The skills make the agent **verify every deadline, authority and address on official sources** and cite them. Facts marked "at the time of writing" are from late 2026. When in doubt, call:
  - Zielona Linia **19524** (labour office),
  - ZUS **22 560 16 00**,
  - KIS **22 330 03 30** (tax),
  - your voivode's infoline.

## Repository layout

```text
skills/<name>/SKILL.md          the skills (open Agent Skills format: YAML front matter + Markdown)
.claude-plugin/plugin.json      Claude Code plugin manifest  (+ marketplace.json)
gemini-extension.json           Gemini CLI extension manifest
AGENTS.md                       skill index for agents without native skills
install.sh                      cross-tool installer (link/copy, enable/disable)
```

## Contributing

Issues and PRs are very welcome, especially:
- other voivodeships and cities (offices, booking systems, e-Doręczenia addresses),
- other residence titles (single permit, student, family reunification, CUKR),
- portal changes ("this screen looks different now"),
- translations of the user-facing summaries.

Please **cite an official source** for every rule, deadline or address. Keep examples free of real personal data.

## License

[MIT](LICENSE) © bbuyukyuksel
