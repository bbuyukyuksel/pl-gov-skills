<div align="center">

# 🇵🇱 pl-gov-skills

**Umiejętności (skills) dla agentów AI, które pomagają osobom mieszkającym w Polsce załatwiać sprawy w polskiej administracji: poprawnie, z właściwymi dokumentami i z potwierdzeniem każdego kroku.**

[English](README.md) · [Türkçe](README.tr.md) · **Polski** · [Українська](README.uk.md) · [Español](README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-blue)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757)
![Codex](https://img.shields.io/badge/OpenAI%20Codex-skills-412991)
![Gemini CLI](https://img.shields.io/badge/Gemini%20CLI-extension-4285F4)
![Copilot](https://img.shields.io/badge/GitHub%20Copilot-skills-24292F)
![Cursor](https://img.shields.io/badge/Cursor-skills-000000)
![Antigravity](https://img.shields.io/badge/Antigravity-skills-34A853)
![ChatGPT](https://img.shields.io/badge/ChatGPT-skill%20upload-10A37F)
![Gemini](https://img.shields.io/badge/Gemini-Gem-8E75B2)

</div>

---

<!-- translation-of: 0.7.0 -->
> Tłumaczenie pliku README.md dla wersji 0.5.0 (2026-12-07). Punktem odniesienia jest wersja angielska: jeśli coś się różni, obowiązuje ona.

Przedłużenie karty pobytu, zmiana pracy, przeprowadzka, rozliczenie PIT, zwolnienie lekarskie, świadczenia na dzieci albo pytanie, czy nadal masz ubezpieczenie: każda z tych spraw to inny urząd, inny portal i inny termin, a wszystko po polsku.

Umiejętności są pisane przede wszystkim z myślą o ekspatach i innych cudzoziemcach, ale działają też dla obywateli UE, Ukraińców i Polaków. Jeśli nie wiesz, od czego zacząć, zacznij od `pl-start-here`.

Te umiejętności zamieniają twojego agenta AI do programowania w uważnego asystenta właśnie do takich spraw. Agent:

- 🔎 **ustala właściwy organ** i jego **oficjalny** adres (w tym skrzynkę e-Doręczeń `AE:PL-…`), sprawdzony na stronie samego urzędu;
- 📄 **sprawdza twoje dokumenty**, zanim ich użyjesz: niepodpisane aneksy, wygasłe umowy najmu, brakujące strony, błędy w tłumaczeniu;
- 🧭 **przechodzi z tobą przez portale rządowe**: MOS, praca.gov.pl, eZUS, e-Doręczenia, gov.pl, e-Urząd Skarbowy, biznes.gov.pl, MojePPK;
- ✍️ **każdą czynność prawną zostawia tobie**: to ty się logujesz, podpisujesz Profilem Zaufanym i klikasz *wyślij*; agent nigdy nie wpisuje twojego numeru IBAN ani haseł;
- 🗂️ **zapisuje każde potwierdzenie** (UPO, potwierdzenie wysłania / otrzymania) w uporządkowanym folderze sprawy i na bieżąco prowadzi dziennik sprawy.

Umiejętności powstały na podstawie praktycznego korzystania z prawdziwych portali, więc opisują pułapki, o których oficjalne strony nie wspominają: pola formularzy przyjmujące tylko wartości ze słownika, limity rozmiaru plików, e-usługi niedostępne dla obywateli spoza UE, fikcję doręczenia po 14 dniach i inne.

## Umiejętności

| Umiejętność | Użyj, gdy… | Co robi |
|---|---|---|
| [`pl-gov-basics`](skills/pl-gov-basics/SKILL.md) | zawsze (ładowana jako pierwsza) | Podstawowe zasady: człowiek podpisuje i wysyła, każdy fakt sprawdzany w oficjalnych źródłach, folder i dziennik sprawy, wskazówki do obsługi rządowych formularzy w Angularze w przeglądarce |
| [`pl-check-box`](skills/pl-check-box/SKILL.md) | *„sprawdź moje e-Doręczenia”*, *„wyślij pismo do wojewody”* | Założenie skrzynki, czytanie pism (z zasadą **fikcji doręczenia po 14 dniach**), ustalenie oficjalnego adresu urzędu, wysyłanie podpisanych pism, pobieranie potwierdzeń |
| [`pl-notify-job-change`](skills/pl-notify-job-change/SKILL.md) | *„nie mam już pracy”*, *„mam nową pracę”* | Powiadomienie wojewody przy zezwoleniach związanych z pracą (Niebieska Karta UE, zezwolenie jednolite), rejestracja jako bezrobotny (KRB) w urzędzie pracy, dokumenty, które trzeba dostać od byłego pracodawcy (świadectwo pracy, paski płacowe, PIT-11), z terminami ustawowymi, zgłoszenie nowej pracy. [Notatki do KRB](skills/pl-notify-job-change/KRB.md) pole po polu |
| [`pl-register-address`](skills/pl-register-address/SKILL.md) | *„czy mam meldunek?”*, *„chcę się zameldować”* | Sprawdzenie rejestru PESEL, weryfikacja umowy najmu i aneksów, połączenie ich w jeden PDF, wybór: online czy w urzędzie (online **tylko dla PL/UE/EFTA**), przygotowanie formularza, znalezienie urzędu |
| [`pl-check-zus`](skills/pl-check-zus/SKILL.md) | *„sprawdź mój ZUS”*, *„czy mam ubezpieczenie?”* | Historia składek, tytuły ubezpieczenia, wyrejestrowanie przez pracodawcę (ZWUA), status w NFZ, test **365 dni / 18 miesięcy** dla zasiłku, pisemne podsumowanie |
| [`pl-check-ppk`](skills/pl-check-ppk/SKILL.md) | *„gdzie jest moje PPK?”*, *„PPK w nowej pracy”*, *„PPK, jeśli wyjadę z Polski”* | Wszystkie rachunki PPK w MojePPK przez login.gov.pl (**nie trzeba pytać działu kadr**). Poza tym: dostęp do portalu instytucji finansowej, PPK w nowej pracy (rezygnacja, ponowne zapisanie, transfer), skutki podatkowe i w ZUS oraz możliwości przy wyjeździe z Polski |
| [`pl-report-extra-income`](skills/pl-report-extra-income/SKILL.md) | *„czy muszę wykazać akcje / kryptowaluty / odsetki od oszczędności?”*, *„PIT-38”* | Dochody spoza PIT-11: PIT-38 przy brokerach zagranicznych lub w aplikacjach bez PIT-8C, CFD, kryptowaluty, zagraniczne dywidendy i odsetki. Stosuje **kurs NBP z dnia poprzedniego** (skrypt pomocniczy), FIFO, odliczenie podatku zapłaconego za granicą oraz rozliczanie strat / nadwyżki kosztów kryptowalut w kolejnych latach, a **PIT/ZG dołącza tylko tam, gdzie ma zastosowanie**. Opracowane na podstawie broszury MF i ustawy o PIT |
| [`pl-check-tax-office`](skills/pl-check-tax-office/SKILL.md) | *„który urząd skarbowy?”*, *„czy mój PIT-11 jest poprawny?”* | Właściwy urząd skarbowy, **sprawdzenie PIT-11 pole po polu** (z paskami płacowymi i eZUS), Twój e-PIT, saldo i zaległości, skrzynka w e-US |
| [`pl-start-here`](skills/pl-start-here/SKILL.md) | *„dopiero co przeprowadzka do Polski – od czego zacząć?”*, *„co muszę załatwić?”* | Krótki profil (grupa obywatelstwa, tytuł pobytowy, forma pracy, rodzina), potem właściwe umiejętności we właściwej kolejności, z pierwszymi terminami |
| [`pl-deadlines`](skills/pl-deadlines/SKILL.md) | *„jakie mam terminy?”*, *„przypomnij mi”* | Jeden kalendarz sprawy na podstawie sprawdzonych reguł z umiejętności i otrzymanych pism, liczenie terminów według polskich przepisów (KPA art. 57, Ordynacja art. 12, dni ustawowo wolne), eksport do `.ics` |
| [`pl-digital-identity`](skills/pl-digital-identity/SKILL.md) | *„nie mam numeru PESEL”*, *„Profil Zaufany”*, *„zastrzeż PESEL”* | PESEL dla cudzoziemców (od 2026 r. osobiście), zastrzeżenie numeru PESEL, sposoby założenia Profilu Zaufanego i jego ważność, co mObywatel oferuje osobom bez polskiego obywatelstwa, porównanie podpisów |
| [`pl-check-health-insurance`](skills/pl-check-health-insurance/SKILL.md) | *„czy mam ubezpieczenie?”*, *„eWUŚ świeci na czerwono”*, *„jak ubezpieczyć rodzinę?”* | Ubezpieczenie w NFZ według tytułu, zasada 30 dni po ustaniu ubezpieczenia, członkowie rodziny (ZCNA, 7 dni), dobrowolne ubezpieczenie w NFZ, sprawdzenie w eWUŚ / IKP, EKUZ |
| [`pl-residence-permit`](skills/pl-residence-permit/SKILL.md) | *„kończy mi się karta”*, *„wniosek w MOS”*, *„przedłużenie Niebieskiej Karty”* | Zezwolenia na pobyt czasowy w **MOS** (od 27 kwietnia 2026 r.): które zezwolenie, termin, załącznik od pracodawcy, opłaty, podpis i UPO, wezwania, odwołanie, odbiór karty, obowiązki w czasie ważności zezwolenia |
| [`pl-file-pit37`](skills/pl-file-pit37/SKILL.md) | *„PIT-37”*, *„wspólne rozliczenie z małżonkiem”*, *„ulga na dzieci”* | Roczny PIT-37 w Twoim e-PIT: kiedy jest właściwy, rozliczenie wspólne / jako osoba samotnie wychowująca dziecko, ulgi z PIT/O z rocznymi limitami i numerami pól, 1,5% dla OPP, zwrot, korekta |
| [`pl-sick-leave`](skills/pl-sick-leave/SKILL.md) | *„jestem na L4”*, *„kto płaci za chorobowe?”*, *„zasiłek opiekuńczy”* | e-ZLA, wynagrodzenie chorobowe a zasiłek chorobowy z ZUS w zależności od statusu, okresy wyczekiwania, 182/270 dni, zasiłek po ustaniu zatrudnienia, zasiłek opiekuńczy, zasady i kontrole w czasie zwolnienia (zmiany z 2026 r.) |
| [`pl-family-benefits`](skills/pl-family-benefits/SKILL.md) | *„800+”*, *„babciowe”*, *„becikowe”* | 800+ (z warunkami dotyczącymi pracy i nauki w szkole, które od 2026 r. obowiązują cudzoziemców), Aktywny rodzic, becikowe, zasiłek rodzinny, Dobry Start: kwoty, warunki, jak złożyć wniosek, co zgłaszać |
| [`pl-start-business`](skills/pl-start-business/SKILL.md) | *„chcę otworzyć JDG”*, *„umowa B2B”*, *„ryczałt 12%”* | Kto może prowadzić JDG (tytuły pobytowe, art. 4), rejestracja w CEIDG, porównanie form opodatkowania, etapy składek ZUS z kwotami na 2026 r., limit VAT, KSeF, bieżące obowiązki |
| [`pl-lek-exam`](skills/pl-lek-exam/SKILL.md) | *„gdzie jest mój wniosek na LEK?”*, *„termin LEK”*, *„błędne dane w SMK”* | Lekarski Egzamin Końcowy przez SMK i CEM: kto może przystąpić, terminy zgłoszeń (30 listopada / 15 lipca), najbliższy termin, opłaty, wniosek w nowym SMK, poprawa danych zanim CEM umieści je na dokumentach, kontakt z CEM (e-mail a ePUAP), dzień egzaminu, wynik i e-zaświadczenie |

## Instalacja

Działa każde narzędzie, które obsługuje otwarty format Agent Skills (`SKILL.md`). Wybierz swoje. Każda opcja instaluje **wszystkie umiejętności jako jedną grupę**, więc można je włączać i wyłączać razem.

<details open>
<summary><b>Claude Code</b>: wtyczka (zalecane)</summary>

```text
/plugin marketplace add bbuyukyuksel/pl-gov-skills
/plugin install pl-gov@pl-gov-skills
```

- Wszystko włączysz lub wyłączysz naraz w `/plugin` albo poleceniami `claude plugin disable pl-gov@pl-gov-skills` / `claude plugin enable pl-gov@pl-gov-skills`.
- Umiejętności pojawiają się jako `pl-gov:pl-check-zus` itd.
</details>

<details>
<summary><b>OpenAI Codex CLI</b></summary>

```bash
git clone https://github.com/bbuyukyuksel/pl-gov-skills && cd pl-gov-skills
./install.sh codex          # links into ~/.codex/skills (respects $CODEX_HOME)
```

Uruchom ponownie Codex. Wszystko wyłączysz poleceniem `./install.sh --disable codex`.
</details>

<details>
<summary><b>Gemini CLI</b></summary>

Jako rozszerzenie (jeden przełącznik: `gemini extensions disable pl-gov`):

```bash
gemini extensions install https://github.com/bbuyukyuksel/pl-gov-skills
```

albo jako zwykłe umiejętności: `./install.sh gemini` (dowiązania w `~/.gemini/skills`).
</details>

<details>
<summary><b>GitHub Copilot</b> (CLI, tryb agenta w VS Code, agent w chmurze)</summary>

```bash
./install.sh copilot                    # personal: ~/.copilot/skills
./install.sh --project ~/my-case        # project: .claude/skills (read by Copilot) + AGENTS.md index
```
</details>

<details>
<summary><b>Cursor</b></summary>

Cursor czyta umiejętności z `~/.claude/skills`, `~/.codex/skills`, `.agents/skills` i `.cursor/skills`.
- Jeśli masz już instalację dla Claude lub Codex, nic więcej nie trzeba robić.
- W przeciwnym razie: `./install.sh cursor` (`~/.cursor/skills`) albo `./install.sh --project ~/my-case`.
</details>

<details>
<summary><b>Google Antigravity</b></summary>

```bash
./install.sh antigravity                 # ~/.gemini/config/skills (global)
./install.sh --project ~/my-case         # workspace: .agents/skills
```

Załadowane umiejętności zobaczysz w *Customizations* w panelu agenta. Starsze wersje używały `~/.gemini/antigravity/skills`; w razie potrzeby użyj `--dir`.
</details>

<details>
<summary><b>ChatGPT</b> / <b>Gemini</b> / <b>claude.ai</b> (aplikacje webowe i desktopowe)</summary>

**Agent przeglądarkowy** (agent przechodzi z Tobą przez portale, logujesz się i podpisujesz Ty):
- **claude.ai:** [Claude in Chrome](https://claude.com/chrome), z przesłanymi umiejętnościami (niżej).
- **ChatGPT:** tryb agenta. Działa w przeglądarce w chmurze: przejmujesz sterowanie przy logowaniu i podpisie, a potwierdzenia (UPO itp.) zapisujesz we własnym folderze.
- **Gemini:** agent przeglądarkowy Gemini, jeśli Twój plan go oferuje, z Gemem opisanym niżej.

**Umiejętności lub plik wiedzy** (bez agenta przeglądarkowego asystent prowadzi Cię krok po kroku: oficjalny adres, dokładna polska nazwa przycisku lub pola, co powinno się pokazać; `pl-gov-basics` §5a):

```bash
./install.sh --zip       # dist/<skill>.zip, jeden zip na umiejętność
./install.sh --chat      # dist/chat/: instructions.md + pl-gov-skills-knowledge.md (wszystkie umiejętności w jednym pliku)
```

Bez klonowania repozytorium? Te same pliki są w [Releases](https://github.com/bbuyukyuksel/pl-gov-skills/releases).

- **ChatGPT:** Skills → Add → Upload, jeden zip na umiejętność (administrator przestrzeni roboczej może musieć na to zezwolić). Albo GPT / Projekt: wklej `instructions.md`, dodaj plik wiedzy.
- **Gemini:** Gems → Nowy Gem: wklej `instructions.md` do instrukcji, dodaj `pl-gov-skills-knowledge.md` jako wiedzę.
- **claude.ai:** Settings → Capabilities → Skills → Upload, jeden zip na umiejętność. Albo Projekt z tymi samymi dwoma plikami.
- Przesyłając zipy, dodaj też `pl-gov-basics`.
</details>

<details>
<summary><b>Cokolwiek innego</b> (OpenCode, Aider, własne agenty…)</summary>

```bash
./install.sh agents              # ~/.agents/skills (cross-tool location)
./install.sh --dir /any/path     # any folder that expects <name>/SKILL.md
./install.sh --project ~/my-case # .claude/skills + .agents/skills + a skill index in AGENTS.md
```

Agentom bez natywnej obsługi umiejętności wystarczy napisać: *„postępuj zgodnie z AGENTS.md”*. Ten plik zawiera indeks wszystkich umiejętności.
</details>

**Opcje `install.sh`:**
- Domyślnie tworzone są **dowiązania symboliczne**, więc `git pull` aktualizuje wszystkie narzędzia. Użyj `--copy`, jeśli chcesz niezależne kopie.
- `--disable` usuwa tylko to, co zainstalował skrypt; `--enable` przywraca to z powrotem.
- Uruchomiony bez argumentów skrypt instaluje umiejętności dla każdego agenta, którego znajdzie (Claude, Codex, Gemini, Copilot).

> **Unikaj duplikatów:** instaluj każdą umiejętność tylko raz w danym narzędziu. Na przykład nie używaj jednocześnie wtyczki Claude i `./install.sh claude`. Cursor i tak czyta foldery Claude i Codex.

## Jak używać

Uruchom agenta w **pustym folderze sprawy**. Agent utworzy w nim `documents/` i dziennik sprawy. Potem opisz swoją sytuację w dowolnym języku:

```text
Moje zezwolenie na pracę jest związane z pracodawcą, a umowa kończy się w przyszłym miesiącu. Zrób mi listę kontrolną z terminami.
Mam już podpisaną umowę z nową firmą. Kogo muszę powiadomić i czy moje zezwolenie jest nadal w porządku?
Pobierz moją historię z ZUS z ostatnich dwóch lat i powiedz, czy przysługuje mi zasiłek dla bezrobotnych.
Zmiana mieszkania: oto nowa umowa najmu. Czy mogę zameldować się online?
Czy w mojej skrzynce e-Doręczeń jest coś nowego? Streść to i wypisz terminy.
Któremu urzędowi skarbowemu podlegam i czy dotarły już wszystkie moje PIT-11?
Od zeszłego miesiąca nie pracuję w starej firmie. Co jeszcze należy mi się od byłego pracodawcy i czy moje pieniądze w PPK są bezpieczne?
Sprzedaż ETF-ów w zagranicznej aplikacji i odsetki z konta oszczędnościowego za granicą: co muszę złożyć i ile podatku zapłacę?
```

Typowy przebieg przy utracie pracy:

```mermaid
flowchart LR
  A[Fakty i dokumenty] --> B[Powiadomienie wojewody<br/>e-Doręczenia, podpisane]
  A --> C[Rejestracja KRB<br/>praca.gov.pl, podpisana]
  B --> D[(Potwierdzenia zapisane)]
  C --> D
  A --> E[Sprawdzenie ZUS / NFZ]
  A --> F[Sprawdzenie meldunku]
  A --> H[Były pracodawca:<br/>świadectwo, paski płacowe, PIT-11]
  A --> I[Sprawdzenie MojePPK]
  D --> G[Dziennik sprawy + przypomnienia z datami]
```

Folder sprawy, który prowadzi agent:

```text
documents/
  1_source_documents/   twoje oryginały (karta, umowy, dyplomy, raporty z ZUS)
  2_submissions/        jeden folder na każde złożenie: sent/ + proofs/
  3_ready_packages/     połączone / skompresowane pliki PDF do ponownego użycia
  9_temp_drafts/        niepodpisane szkice (do usunięcia)
CASE_LOG.md             co zrobiono, kiedy, identyfikatory wiadomości, decyzje, źródła, kolejne terminy
```

Do kroków w przeglądarce agent potrzebuje możliwości sterowania przeglądarką, np. [Claude in Chrome](https://claude.com/chrome) lub trybu agenta w ChatGPT. Bez tego asystent prowadzi Cię krok po kroku, a klikasz Ty (zob. instalację dla ChatGPT / Gemini / claude.ai).

## Bezpieczeństwo i prywatność

- **Agent nigdy nie podpisuje, nigdy niczego nie wysyła bez twojej wyraźnej zgody i nigdy nie wpisuje numerów kont, haseł ani kodów SMS.** Oświadczenia składane pod rygorem odpowiedzialności karnej (art. 233 KK) zaznaczasz osobiście.
- **Twoje pliki zostają na twoim komputerze, ale agent je czyta.** Wszystko, co agent przeczyta (karta pobytu, umowy, paski płacowe, formularze podatkowe), trafia do dostawcy AI, z którego korzystasz. To ty decydujesz, co udostępniasz, i **to ty odpowiadasz za to na gruncie RODO** (oraz KVKK lub innych przepisów, które cię dotyczą). To repozytorium nie zawiera żadnych danych osobowych, a `.gitignore` blokuje `documents/`, dzienniki spraw i pliki PDF, jeśli pracujesz wewnątrz klona.
- **To nie jest porada prawna.** Polskie prawo i portale często się zmieniają; na przykład w 2025 r. nowa ustawa o rynku pracy zastąpiła ustawę z 2004 r. Umiejętności każą agentowi **sprawdzać każdy termin, organ i adres w oficjalnych źródłach** i je cytować. Informacje oznaczone jako „aktualne w chwili pisania” pochodzą z końca 2026 r. W razie wątpliwości zadzwoń:
  - Zielona Linia **19524** (urząd pracy),
  - ZUS **22 560 16 00**,
  - KIS **22 330 03 30** (podatki),
  - infolinia twojego urzędu wojewódzkiego.

## Dla programistów i współtwórców

Każda umiejętność ma datę weryfikacji i datę kolejnego przeglądu, a oficjalne źródła, na których się opiera, są automatycznie obserwowane pod kątem zmian ([Freshness, versions & updates](README.md#freshness-versions--updates), po angielsku). Repozytorium chronią przed danymi osobowymi skaner, hooki git i CI ([Privacy](README.md#privacy), [SECURITY.md](SECURITY.md)). Zgłoszenia i pull requesty są mile widziane: tylko oficjalne źródła i **żadnych danych osobowych** (zob. [Contributing](README.md#contributing) i [CONTRIBUTING.md](CONTRIBUTING.md)). Mile widziane są też tłumaczenia tego README.

## Licencja

[MIT](LICENSE) © bbuyukyuksel
