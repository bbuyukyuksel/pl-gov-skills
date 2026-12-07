# pl-digital-identity: verification log (2026-12-07)

Copies of every source are in `src/` (act PDFs + extracted text, gov.pl HTML + text, regulamin PDF). Quotes are verbatim Polish.

## PESEL: assignment (ewid = ustawa o ewidencji ludności, Dz.U. 2026 poz. 384)

| Claim in SKILL.md | Quote | Source |
|---|---|---|
| Foreigners living in PL are in the PESEL register | „W rejestrze PESEL gromadzone są dane: … 3) cudzoziemców zamieszkujących na terytorium Rzeczypospolitej Polskiej." | ewid art. 7 ust. 1 pkt 3 |
| Others obliged by law get it on request | „W rejestrze PESEL mogą być gromadzone dane osób obowiązanych na podstawie odrębnych przepisów do posiadania numeru PESEL." / „Osobie, o której mowa w art. 7 ust. 2, numer PESEL nadaje się na jej wniosek." | ewid art. 7 ust. 2, art. 16 ust. 2 |
| Automatic at meldunek | „organ gminy właściwy do zameldowania na pobyt stały albo pobyt czasowy – w stosunku do osób, o których mowa w art. 7 ust. 1 pkt 1 i 3" | ewid art. 17 ust. 1 pkt 2 |
| >30 days meldunek → PESEL automatically | „Dostaniesz numer PESEL z urzędu – jeśli zameldujesz się w Polsce na pobyt powyżej 30 dni." | gov-pesel-foreigners |
| Paper, handwritten signature, any gmina | „Wniosek o nadanie numeru PESEL … składa na piśmie utrwalonym w postaci papierowej, opatrzonym własnoręcznym podpisem do dowolnego organu gminy." | ewid art. 18 ust. 1 |
| In person for non-EU/EFTA/CH/UK-agreement foreigners, except children born in PL; since 1 January 2026 | „– wymagane jest jej osobiste stawiennictwo, z wyjątkiem dzieci urodzonych na terytorium Rzeczypospolitej Polskiej." Footnote 14: „wszedł w życie z dniem 1 stycznia 2026 r." | ewid art. 18 ust. 1a |
| Legal basis must be stated | „Wniosek o nadanie numeru PESEL zawiera wskazanie podstawy prawnej…" / „Jeśli jakiś urząd (na przykład ZUS czy urząd skarbowy) wymaga podania numeru PESEL – powinien wskazać ci również podstawę prawną." | ewid art. 18 ust. 2; gov-pesel-foreigners |
| 7 days to fix gaps | „należy wezwać wnioskodawcę do usunięcia braków w terminie 7 dni z pouczeniem, że ich nieusunięcie spowoduje pozostawienie wniosku bez rozpoznania." | ewid art. 18 ust. 3 |
| Free, accepted immediately, notice | „Usługa jest bezpłatna." „Urzędnik przyjmie twoje zgłoszenie od razu. … dostaniesz powiadomienie o nadaniu numeru PESEL." | gov-pesel-foreigners; ewid art. 21 ust. 1 |
| Format | „Numer PESEL jest to jedenastocyfrowy symbol numeryczny … zawierający datę urodzenia, numer porządkowy, oznaczenie płci oraz liczbę kontrolną" | ewid art. 15 ust. 2 |

## PESEL: restriction (zastrzeżenie)

| Claim | Quote | Source |
|---|---|---|
| Any adult in the register, free | „Osobie pełnoletniej, której dane są gromadzone w rejestrze PESEL, umożliwia się nieodpłatne zastrzeżenie i cofnięcie zastrzeżenia numeru PESEL." | ewid art. 23e ust. 1 |
| Online after art. 20a login, or app certificate, or in person at any gmina | „przy użyciu usługi elektronicznej … po uwierzytelnieniu: a) w sposób określony w art. 20a ust. 1 … albo b) przy użyciu certyfikatu … 2) na wniosek składany osobiście w organie dowolnej gminy na piśmie … opatrzonym własnoręcznym podpisem." | ewid art. 23e ust. 2 |
| Foreigner's ID at gmina | „Jeżeli wnioskodawcą jest cudzoziemiec, jego tożsamość potwierdza się na podstawie dokumentu podróży cudzoziemca lub innego dokumentu potwierdzającego tożsamość i obywatelstwo." | ewid art. 23i ust. 1 |
| Banks / SKOK / Poczta Polska may offer restriction | „Bank krajowy, spółdzielcza kasa oszczędnościowo-kredytowa oraz operator wyznaczony … może nieodpłatnie umożliwić dokonywanie zastrzeżenia numeru PESEL" | ewid art. 23f ust. 1 |
| Temporary lifting; 30-minute lock | „Cofnięcia zastrzeżenia … można dokonać także czasowo, wskazując chwilę ponownego zastrzeżenia" / „Nie można dokonać zgłoszenia zastrzeżenia numeru PESEL przez 30 minut od chwili, w której dokonano cofnięcia" | ewid art. 23d ust. 3, 5 |
| Anyone can verify another PESEL with document number | „Każdy może nieodpłatnie zweryfikować informację o aktualnym zastrzeżeniu numeru PESEL…" + „numeru PESEL oraz serii i numeru ostatniego dokumentu podróży cudzoziemca…" | ewid art. 23j ust. 1, ust. 2 pkt 2 lit. b |
| Own record + who verified it | „umożliwia się wgląd do informacji o tym, kto i kiedy dokonywał weryfikacji zastrzeżenia jej numeru PESEL" | ewid art. 23l ust. 1 |
| Certificate at any gmina | „Organ dowolnej gminy, na wniosek zainteresowanej osoby … obowiązany jest wydać zaświadczenie" | ewid art. 23k ust. 2 |
| Effects / what is not blocked | „nie można z jego użyciem: otworzyć nowego rachunku bankowego … wziąć kredytu lub pożyczki … podpisać aktu notarialnego … wyrobić kopii karty SIM … wypłacić w placówce bankowej kwoty powyżej trzykrotności minimalnego wynagrodzenia" ; „Instytucja może wstrzymać taką wypłatę na 12 godzin." ; not an obstacle to „podpisaniu umowy o pracę … korzystaniu z profilu zaufanego" | mc-zastrzez-pesel |
| Web service at mObywatel.gov.pl | „można zrobić to w urzędzie gminy lub na stronie internetowej mObywatel.gov.pl" | mc-zastrzez-pesel |
| Default: keep restricted | „Ministerstwo Cyfryzacji zaleca, aby domyślnie PESEL był zastrzeżony i tylko tymczasowo cofać zastrzeżenie" | mc-zastrzez-pesel-app |
| App service needs valid Certificate, adult | „mają ważny Certyfikat. 2) są pełnoletnie i posiadają pełną zdolność do czynności prawnych." | regulamin 49.0.0 zał. 18 §3 |

## Profil Zaufany (inf = ustawa o informatyzacji, Dz.U. 2026 poz. 1241)

| Claim | Quote | Source |
|---|---|---|
| Definition; legal capacity | „profil zaufany – środek identyfikacji elektronicznej … osobę fizyczną, która posiada pełną albo ograniczoną zdolność do czynności prawnych" | inf art. 3 pkt 14 |
| 13+, PESEL | „każda osoba, która: ukończyła 13 lat, ma numer PESEL, posiada pełną lub ograniczoną zdolność do czynności prawnych" | pz-faq |
| Data checked against PESEL register; auto-update | „dane … są weryfikowane automatycznie z danymi zawartymi w rejestrze PESEL" / „jest dokonywana automatyczna aktualizacja" | inf art. 20ad ust. 2–4 |
| Confirmation point with ID or other document | „b) innego dokumentu tożsamości, jeżeli umożliwia on jednoznaczne potwierdzenie tożsamości osoby … posiadającej numer PESEL" ; FAQ: „np. dowód osobisty, paszport, karta pobytu" | inf art. 20c ust. 1 pkt 1; pz-faq |
| Self-confirmation via qualified signature, bank, profil osobisty | art. 20c ust. 1 pkt 2, 3, 4 („…przy nieodpłatnym wykorzystaniu środka identyfikacji elektronicznej stosowanego do uwierzytelniania w systemie teleinformatycznym banku krajowego…") | inf art. 20c ust. 1 |
| Points by law | „Funkcję punktu potwierdzającego pełni: 1) konsul; 2) naczelnik urzędu skarbowego; 3) wojewoda; 4) Zakład Ubezpieczeń Społecznych; 5) Narodowy Fundusz Zdrowia." | inf art. 20c ust. 2 (ust. 2a, 3 for GPs, banks, post, SKOK) |
| Any point, also abroad | „Profil zaufany możesz potwierdzić w dowolnym punkcie potwierdzającym, również za granicą." | pz-faq |
| Video: Polish documents; compares with Polish ID register | „ważny polski dowód osobisty lub ważny polski paszport" ; „z wizerunkiem tego wnioskodawcy pobranym z Rejestru Dowodów Osobistych" | pz-faq; inf art. 20cb ust. 2 |
| Bank list limited | „Lista banków, które umożliwiają założenie profilu zaufanego, jest ograniczona." | pz-faq |
| Foreign phone: call helpline | „Skontaktuj się z service desk telefonicznie pod numerem + 48 (42) 253 54 50 celem weryfikacji numeru." | pz-faq |
| One valid PZ | „Możesz mieć tylko jeden ważny profi zaufany" | pz-faq |
| 3 years, extend | „Profil zaufany jest ważny przez 3 lata od dnia potwierdzenia wniosku. W każdej chwili możesz przedłużyć jego ważność o kolejne 3 lata." | pz-faq |
| Extension ways | „Przedłużenie ważności profilu zaufanego może nastąpić w sposób, o którym mowa w ust. 1 pkt 1, 2 i 4, albo przy wykorzystaniu profilu zaufanego." | inf art. 20c ust. 1a |
| Authorisation SMS / push / bank | „Są trzy metody autoryzacji podpisu zaufanego: Autoryzacja SMS … Autoryzacja Push … Autoryzacja przez bank" | pz-faq |
| Podpis zaufany = handwritten | „Dane w postaci elektronicznej opatrzone podpisem zaufanym są równoważne pod względem skutków prawnych dokumentowi opatrzonemu podpisem własnoręcznym, chyba że przepisy odrębne stanowią inaczej." | inf art. 20ae ust. 2 |

## login.gov.pl and signatures

| Claim | Quote | Source |
|---|---|---|
| Accepted login means | „1) środka identyfikacji elektronicznej wydanego w systemie … przyłączonym do węzła krajowego … 2) … w notyfikowanym systemie … 3) danych weryfikowanych za pomocą kwalifikowanego certyfikatu podpisu elektronicznego" | inf art. 20a ust. 1 |
| National eID: PZ, profil osobisty, profil mObywatel | „a) profil zaufany, b) profil osobisty, c) profil mObywatel" | inf art. 20aa ust. 1 pkt 1 |
| Podpis osobisty in app needs e-dowód + PIN2 | „Użytkownik, który ukończył 18 lat i posiada e-dowód: z aktywną warstwą elektroniczną, z Certyfikatem Podpisu Osobistego oraz z ustawionym PIN2." | regulamin zał. 27 §3 |

## mObywatel (mob = ustawa o aplikacji mObywatel, Dz.U. 2026 poz. 1232; reg = regulamin 49.0.0)

| Claim | Quote | Source |
|---|---|---|
| User = authenticated with name + PESEL | „została uwierzytelniona w sposób, o którym mowa w art. 20a ust. 1 … przy użyciu środka identyfikacji elektronicznej zawierającego co najmniej: imię (imiona), nazwisko oraz numer PESEL" | mob art. 4 ust. 1 pkt 1 |
| mObywatel document = Polish citizenship | „dokument mObywatel – dokument mobilny stwierdzający tożsamość i obywatelstwo polskie użytkownika" | mob art. 2 pkt 8 |
| App needs activated mObywatel document | „nie ma ważnego środka identyfikacji elektronicznej … czy nie ma aktywowanego dokumentu mObywatel." | reg §2/§3 (p. 10–11) |
| mDowód: Polish citizens | „Użytkownikiem mDowodu może zostać wyłącznie osoba fizyczna, która … 1) posiada numer PESEL; 2) posiada obywatelstwo polskie" | reg zał. 1 §3 |
| Diia.pl for Ukrainians | „Usługa Diia.pl pozwala na pobranie danych osobowych i wizerunku Użytkownika … na podstawie art. 10 … ustawy o pomocy obywatelom Ukrainy" | reg zał. 8 §2 |
| School/student IDs | mob art. 4 ust. 7 | mob |
| Website features | „Serwis mObywatel.gov.pl zapewnia m.in.: łatwy dostęp do e-skrzynek pocztowych … historię Twoich spraw." | gov-mobywatel |

## Security

| Claim | Quote | Source |
|---|---|---|
| Don't share credentials; read SMS; block SIM; check address; strong password | „Nie udostępniaj nikomu danych identyfikacyjnych (np. loginu, hasła)…" „Uważnie czytaj treści SMS-ów…" „zablokuj niezwłocznie kartę SIM u operatora" „Sprawdź, czy adres strony internetowej jest poprawny" „co najmniej 12 znaków, duże i małe litery, znak specjalny, liczby" | pz-security |

## Items marked (verify) / open

1. PZ 3-year validity comes from the FAQ; the act delegates it to a regulation (inf art. 20d pkt 1 lit. a). The regulation was not downloaded.
2. Whether an **expired** PZ can still be extended online, or must be re-confirmed. The FAQ only covers extension of a valid profile.
3. Which mObywatel.gov.pl (browser) services work for a foreigner without mDowód. Only e-mailboxes, case history and PESEL restriction are sourced.
4. Whether a non-Polish, non-Ukrainian foreigner can activate the mObywatel **app** at all. The terms imply not (activated mObywatel document needed), but no page says so explicitly.
5. Regulamin version: 49.0.0 was found via search on gov.pl. MC BIP still links v4.75. Confirm the current terms in the app.
6. Podpis osobisty is limited to Polish ID holders, which follows from ustawa o dowodach osobistych (not downloaded). Its exact legal effect was not checked.
7. Qualified signature has EU-wide equivalence to a handwritten signature (eIDAS art. 25(2)). The EU regulation was not downloaded.
8. The task's URLs `/web/gov/uzyskaj-numer-pesel` and `/web/gov/zastrzez-swoj-numer-pesel` returned 301 to the gov.pl home page. `/web/gov/zaloz-profil-zaufany` served the PZ home page. Replacements are used above.
9. ewid art. 23i ust. 1a and the new wording of art. 23j ust. 2 pkt 2 lit. b (other identity document for foreigners) are **not yet in force**: they apply from a date set by a future komunikat.
10. "PESEL restriction" in the bank/post channel is restriction only (art. 23f mentions only zastrzeżenie). Lifting it there is not provided.
