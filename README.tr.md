<div align="center">

# 🇵🇱 pl-gov-skills

**Polonya'da yaşayanların Polonya bürokrasisiyle başa çıkmasına yardım eden yapay zekâ agent skill'leri: doğru şekilde, doğru belgelerle ve her adımın kanıtıyla.**

[English](README.md) · **Türkçe** · [Polski](README.pl.md) · [Українська](README.uk.md) · [Español](README.es.md)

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
> README.md'nin 0.5.0 sürümü (2026-12-07) için çevirisidir. Esas metin İngilizce sürümdür: ikisi farklıysa İngilizce sürüm geçerlidir.

Oturum iznini yenilemek, iş değiştirmek, taşınmak, PIT beyannamesi vermek, hastalık izni, çocuk yardımları ya da hâlâ sigortalı olup olmadığınızı merak etmek: bunların her biri farklı bir kurum, farklı bir portal ve farklı bir süre demek, hepsi de Lehçe.

Bu skill'ler yapay zekâ agent'ınızı tam bu işler için dikkatli bir yardımcıya dönüştürür. Agent:

- 🔎 **yetkili kurumu** ve **resmî** adresini (e-Doręczenia `AE:PL-…` kutusu dahil) kurumun kendi sitesinden kontrol ederek bulur;
- 📄 **belgelerinizi kullanmadan önce kontrol eder**: imzasız ekler, süresi dolmuş kira sözleşmeleri, eksik sayfalar, çeviri hataları;
- 🧭 **resmî portallarda sizinle birlikte ilerler**: MOS, praca.gov.pl, eZUS, e-Doręczenia, gov.pl, e-Urząd Skarbowy, biznes.gov.pl, MojePPK;
- ✍️ **hukuki işlemlerin hepsini size bırakır**: giriş yapan, Profil Zaufany ile imzalayan ve *gönder*e basan sizsiniz; agent IBAN'ınızı ya da şifrelerinizi asla yazmaz;
- 🗂️ **her kanıtı** (UPO, potwierdzenie wysłania / otrzymania) düzenli bir dosya klasörüne kaydeder ve bir dosya günlüğü tutar.

Skill'ler gerçek portallar kullanılarak yazıldı. Bu yüzden resmî sayfaların söylemediği pratik tuzakları da içerir: yalnızca listeden seçilebilen form alanları, dosya boyutu sınırları, AB dışı vatandaşlara kapalı e-hizmetler, 14 gün sonra tebliğ edilmiş sayılma ve daha fazlası.

Skill'ler önce expat'ler ve diğer yabancılar için yazıldı, ama AB vatandaşları, Ukraynalılar ve Polonyalılar için de çalışır. Nereden başlayacağınızdan emin değilseniz `pl-start-here` ile başlayın.

## Skill'ler

| Skill | Ne zaman kullanılır | Ne yapar |
|---|---|---|
| [`pl-gov-basics`](skills/pl-gov-basics/SKILL.md) | her zaman (ilk yüklenir) | Temel kurallar: imzalayan ve gönderen insandır, her bilgi resmî kaynaktan doğrulanır, dosya klasörü ve günlük, devlet formları için tarayıcı ipuçları |
| [`pl-check-box`](skills/pl-check-box/SKILL.md) | *"e-Doręczenia kutumu kontrol et"*, *"voyvodaya mektup gönder"* | Posta kutusunu oluşturur, mektupları okur (**14 gün sonra tebliğ sayılma** kuralıyla), kurumun resmî adresini bulur, imzalı mektup gönderir, kanıtları indirir |
| [`pl-notify-job-change`](skills/pl-notify-job-change/SKILL.md) | *"işimi kaybettim"*, *"yeni iş buldum"* | İşe bağlı izinler (Blue Card, tek izin) için voyvodaya bildirim, iş kurumunda (KRB) işsiz kaydı, eski işverenden istenecek belgeler (świadectwo pracy, bordrolar, PIT-11) ve yasal süreleri, yeni işin bildirilmesi. Alan alan [KRB notları](skills/pl-notify-job-change/KRB.md) |
| [`pl-register-address`](skills/pl-register-address/SKILL.md) | *"meldunek'im var mı?"*, *"adresimi kaydet"* | PESEL kaydını kontrol eder, kira sözleşmesini ve eklerini doğrular, tek PDF'te birleştirir, online ya da ofis yolunu seçer (online yalnızca **PL/AB/EFTA**), formu hazırlar, ofisi bulur |
| [`pl-check-zus`](skills/pl-check-zus/SKILL.md) | *"ZUS'umu kontrol et"*, *"sigortalı mıyım?"* | Prim geçmişi, sigorta başlıkları, işverenin kaydı silmesi (ZWUA), NFZ durumu, **18 ayda 365 gün** işsizlik maaşı testi, yazılı özet |
| [`pl-check-ppk`](skills/pl-check-ppk/SKILL.md) | *"PPK'm nerede?"*, *"yeni işte PPK"*, *"Polonya'dan ayrılırsam PPK"* | MojePPK'da login.gov.pl ile tüm PPK hesapları (**İK'ya sormaya gerek yok**). Ayrıca kurumun portalına giriş, yeni işte PPK (çıkış, yeniden kayıt, transfer), vergi ve ZUS etkileri, Polonya'dan ayrılırken seçenekler |
| [`pl-report-extra-income`](skills/pl-report-extra-income/SKILL.md) | *"hisse / kripto / mevduat faizimi beyan etmeli miyim?"*, *"PIT-38"* | PIT-11 dışındaki gelirler: PIT-8C vermeyen yabancı ya da uygulama aracı kurumları için PIT-38, CFD, kripto, yabancı temettü ve faiz. **Bir önceki günün NBP kuru** (yardımcı betik), FIFO, yabancı vergi mahsubu, zarar / kripto maliyeti devri, **PIT/ZG yalnızca gerektiğinde**. MF broşürü ve PIT kanunundan hazırlandı |
| [`pl-check-tax-office`](skills/pl-check-tax-office/SKILL.md) | *"hangi urząd skarbowy?"*, *"PIT-11'im doğru mu?"* | Yetkili vergi dairesi, **alan alan PIT-11 incelemesi** (bordrolar ve eZUS ile karşılaştırarak), Twój e-PIT, bakiye ve borçlar, e-US gelen kutusu |
| [`pl-start-here`](skills/pl-start-here/SKILL.md) | *"Polonya'ya yeni taşındım"*, *"ne yapmam gerekiyor?"* | Kısa profil (vatandaşlık grubu, oturum belgesi, çalışma şekli, aile), sonra doğru skill'ler doğru sırayla ve ilk süreler |
| [`pl-deadlines`](skills/pl-deadlines/SKILL.md) | *"sürelerim neler?"*, *"bana hatırlat"* | Doğrulanmış kurallar ve gelen mektuplardan tek bir dosya takvimi, Polonya'daki süre hesaplama kuralları (KPA art. 57, Ordynacja art. 12, resmî tatiller), `.ics` dışa aktarma |
| [`pl-digital-identity`](skills/pl-digital-identity/SKILL.md) | *"PESEL'im yok"*, *"Profil Zaufany"*, *"zastrzeż PESEL"* | Yabancılar için PESEL (2026'dan beri şahsen başvuru), PESEL kısıtlaması, Profil Zaufany yolları ve geçerliliği, mObywatel'in Polonya vatandaşı olmayanlara sundukları, imza türlerinin karşılaştırması |
| [`pl-check-health-insurance`](skills/pl-check-health-insurance/SKILL.md) | *"sigortalı mıyım?"*, *"eWUŚ kırmızı"*, *"ailemi sigortala"* | Sigorta başlığına göre NFZ kapsamı, sigorta bittikten sonraki 30 gün kuralı, aile üyeleri (ZCNA, 7 gün), gönüllü NFZ sigortası, eWUŚ / IKP kontrolleri, EKUZ |
| [`pl-residence-permit`](skills/pl-residence-permit/SKILL.md) | *"kartımın süresi doluyor"*, *"MOS başvurusu"*, *"Blue Card yenileme"* | **MOS** üzerinden geçici oturum izinleri (27 Nisan 2026'dan beri): hangi izin, başvuru süresi, işveren eki, harçlar, imza ve UPO, çağrı yazıları, itiraz, kartı teslim alma, izin süresince yükümlülükler |
| [`pl-file-pit37`](skills/pl-file-pit37/SKILL.md) | *"PIT-37"*, *"eşimle ortak beyanname"*, *"ulga na dzieci"* | Twój e-PIT'te yıllık PIT-37: ne zaman uygun olduğu, eşle ortak / tek ebeveyn beyanı, yıllık limitleri ve alan numaralarıyla PIT/O indirimleri, OPP %1,5, iade, düzeltme |
| [`pl-sick-leave`](skills/pl-sick-leave/SKILL.md) | *"L4'teyim"*, *"hastalık ödememi kim yapar?"*, *"zasiłek opiekuńczy"* | e-ZLA, duruma göre işveren hastalık ödemesi ve ZUS hastalık parası, bekleme süreleri, 182/270 gün, iş bittikten sonra ödenek, bakım ödeneği, hastalık izni sırasında kurallar ve denetimler (2026 değişiklikleri) |
| [`pl-family-benefits`](skills/pl-family-benefits/SKILL.md) | *"800+"*, *"babciowe"*, *"becikowe"* | 800+ (yabancılar için 2026 çalışma ve okul şartlarıyla), Aktywny rodzic, becikowe, zasiłek rodzinny, Dobry Start: tutarlar, şartlar, nasıl başvurulur, neler bildirilmeli |
| [`pl-start-business`](skills/pl-start-business/SKILL.md) | *"JDG açmak istiyorum"*, *"B2B sözleşme"*, *"ryczałt %12"* | Kimler JDG açabilir (oturum belgesine göre, art. 4), CEIDG kaydı, vergi seçeneklerinin karşılaştırması, 2026 tutarlarıyla ZUS aşamaları, KDV sınırı, KSeF, düzenli yükümlülükler |
| [`pl-lek-exam`](skills/pl-lek-exam/SKILL.md) | *"LEK kaydım nerede?"*, *"LEK sınav tarihi"*, *"SMK'da ismim yanlış"* | SMK ve CEM üzerinden LEK tıp sınavı: kimler girebilir, başvuru süreleri (30 Kasım / 15 Temmuz), sıradaki tarih, ücretler, yeni SMK'da başvuruyu bulma, CEM belgeye basmadan kişisel verileri düzeltme, CEM ile iletişim (e-posta / ePUAP), sınav günü, sonuç ve e-belge |

## Kurulum

Açık Agent Skills biçimini (`SKILL.md`) okuyan her araç çalışır. Kendinizinkini seçin. Her seçenek **tüm skill'leri tek grup olarak** kurar, böylece hepsi birlikte açılıp kapatılabilir.

<details open>
<summary><b>Claude Code</b>: plugin (önerilen)</summary>

```text
/plugin marketplace add bbuyukyuksel/pl-gov-skills
/plugin install pl-gov@pl-gov-skills
```

- Hepsini tek seferde `/plugin` üzerinden ya da `claude plugin disable pl-gov@pl-gov-skills` / `claude plugin enable pl-gov@pl-gov-skills` ile açıp kapatın.
- Skill'ler `pl-gov:pl-check-zus` gibi adlarla görünür.
</details>

<details>
<summary><b>OpenAI Codex CLI</b></summary>

```bash
git clone https://github.com/bbuyukyuksel/pl-gov-skills && cd pl-gov-skills
./install.sh codex          # links into ~/.codex/skills (respects $CODEX_HOME)
```

Codex'i yeniden başlatın. Hepsini `./install.sh --disable codex` ile kapatabilirsiniz.
</details>

<details>
<summary><b>Gemini CLI</b></summary>

Eklenti olarak (`gemini extensions disable pl-gov` ile tek anahtar):

```bash
gemini extensions install https://github.com/bbuyukyuksel/pl-gov-skills
```

ya da düz skill olarak: `./install.sh gemini` (`~/.gemini/skills` içine bağlar).
</details>

<details>
<summary><b>GitHub Copilot</b> (CLI, VS Code agent modu, bulut agent)</summary>

```bash
./install.sh copilot                    # personal: ~/.copilot/skills
./install.sh --project ~/my-case        # project: .claude/skills (read by Copilot) + AGENTS.md index
```
</details>

<details>
<summary><b>Cursor</b></summary>

Cursor skill'leri `~/.claude/skills`, `~/.codex/skills`, `.agents/skills` ve `.cursor/skills` klasörlerinden okur.
- Claude ya da Codex için zaten kurduysanız işiniz bitti.
- Aksi halde: `./install.sh cursor` (`~/.cursor/skills`) ya da `./install.sh --project ~/my-case`.
</details>

<details>
<summary><b>Google Antigravity</b></summary>

```bash
./install.sh antigravity                 # ~/.gemini/config/skills (global)
./install.sh --project ~/my-case         # workspace: .agents/skills
```

Yüklenen skill'leri görmek için agent panelindeki *Customizations* bölümüne bakın. Eski sürümler `~/.gemini/antigravity/skills` kullanıyordu; gerekirse `--dir` kullanın.
</details>

<details>
<summary><b>ChatGPT</b> / <b>Gemini</b> / <b>claude.ai</b> (web ve masaüstü uygulamaları)</summary>

**Tarayıcı agent'ı** (agent portallarda sizinle birlikte ilerler, giriş ve imzayı siz yaparsınız):
- **claude.ai:** [Claude in Chrome](https://claude.com/chrome), skill'ler yüklü olarak (aşağıda).
- **ChatGPT:** agent modu. Bulutta bir tarayıcıda çalışır: giriş ve imza için kontrolü siz alırsınız, belgeleri (UPO vb.) kendi klasörünüze kaydedersiniz.
- **Gemini:** planınızda varsa Gemini'nin tarayıcı agent'ı, aşağıdaki Gem ile.

**Skill veya bilgi dosyası** (tarayıcı agent'ı yoksa asistan sizi adım adım yönlendirir: resmi adres, Lehçe buton/alan adı, sonra ne görmeniz gerektiği; `pl-gov-basics` §5a):

```bash
./install.sh --zip       # dist/<skill>.zip, her skill için bir zip
./install.sh --chat      # dist/chat/: instructions.md + pl-gov-skills-knowledge.md (tüm skill'ler tek dosyada)
```

Repoyu klonlamadınız mı? Aynı dosyaları [Releases](https://github.com/bbuyukyuksel/pl-gov-skills/releases) sayfasından indirin.

- **ChatGPT:** Skills → Add → Upload, her skill için bir zip (workspace yöneticisinin izin vermesi gerekebilir). Ya da bir GPT / Proje: `instructions.md`'yi talimatlara yapıştırın, bilgi dosyasını ekleyin.
- **Gemini:** Gems → Yeni Gem: `instructions.md`'yi talimatlara yapıştırın, `pl-gov-skills-knowledge.md`'yi bilgi olarak ekleyin.
- **claude.ai:** Settings → Capabilities → Skills → Upload, her skill için bir zip. Ya da aynı iki dosyayla bir Proje.
- Zip'lerle yüklüyorsanız `pl-gov-basics`'i de yükleyin.
</details>

<details>
<summary><b>Diğerleri</b> (OpenCode, Aider, özel agent'lar…)</summary>

```bash
./install.sh agents              # ~/.agents/skills (cross-tool location)
./install.sh --dir /any/path     # any folder that expects <name>/SKILL.md
./install.sh --project ~/my-case # .claude/skills + .agents/skills + a skill index in AGENTS.md
```

Skill desteği olmayan agent'lara *"follow AGENTS.md"* demeniz yeterli. Bu dosya tüm skill'leri listeler.
</details>

**`install.sh` seçenekleri:**
- Varsayılan **sembolik bağlantıdır**, böylece bir `git pull` tüm araçları günceller. Bağımsız kopyalar için `--copy` kullanın.
- `--disable` yalnızca betiğin kurduklarını kaldırır; `--enable` geri koyar.
- Argümansız çalıştırılırsa bulduğu her agent için kurar (Claude, Codex, Gemini, Copilot).

> **Çift kurulumdan kaçının:** her skill'i bir araçta yalnızca bir kez kurun. Örneğin hem Claude plugin'ini hem `./install.sh claude`'u kullanmayın. Cursor zaten Claude ve Codex klasörlerini okur.

## Kullanım

Agent'ınızı **boş bir dosya klasöründe** başlatın. Orada `documents/` klasörünü ve bir dosya günlüğü oluşturur. Sonra durumunuzu herhangi bir dilde anlatın:

```text
Çalışma iznim işverenime bağlı ve sözleşmem gelecek ay bitiyor. Bana sürelerle birlikte bir kontrol listesi hazırla.
Yeni bir şirketle sözleşme imzaladım. Kime bildirmem gerekiyor, iznim hâlâ geçerli mi?
Son iki yılın ZUS geçmişimi çıkar ve işsizlik maaşı alıp alamayacağımı söyle.
Taşındım. İşte yeni kira sözleşmem; adresimi online kaydedebilir miyim?
e-Doręczenia kutumda yeni bir şey var mı? Özetle ve süreleri listele.
Hangi vergi dairesine bağlıyım, bütün PIT-11'lerim geldi mi?
Geçen ay işten ayrıldım. Eski işverenimden hâlâ neler almalıyım, PPK param güvende mi?
Yabancı bir uygulamada ETF sattım ve yurt dışındaki bir hesapta faiz kazandım. Ne beyan etmeliyim, ne kadar vergi çıkar?
```

İş kaybında tipik bir akış:

```mermaid
flowchart LR
  A[Bilgiler ve belgeler] --> B[Voyvodaya bildirim<br/>e-Doręczenia, imzalı]
  A --> C[KRB kaydı<br/>praca.gov.pl, imzalı]
  B --> D[(Kanıtlar kaydedildi)]
  C --> D
  A --> E[ZUS / NFZ kontrolü]
  A --> F[Meldunek kontrolü]
  A --> H[Eski işveren:<br/>świadectwo, bordrolar, PIT-11]
  A --> I[MojePPK kontrolü]
  D --> G[Dosya günlüğü + tarihli hatırlatmalar]
```

Tuttuğu dosya klasörü:

```text
documents/
  1_source_documents/   asıl belgeleriniz (kart, sözleşmeler, diplomalar, ZUS raporları)
  2_submissions/        her başvuru için bir klasör: sent/ + proofs/
  3_ready_packages/     tekrar kullanılacak birleştirilmiş / sıkıştırılmış PDF'ler
  9_temp_drafts/        imzasız taslaklar (silinebilir)
CASE_LOG.md             ne, ne zaman yapıldı; mesaj numaraları, kararlar, kaynaklar, sıradaki süreler
```

Tarayıcı adımları için agent'ın tarayıcıyı kontrol edebilmesi gerekir, örneğin [Claude in Chrome](https://claude.com/chrome) ya da ChatGPT agent modu. Bu olmadan asistan sizi adım adım yönlendirir, tıklamaları siz yaparsınız (ChatGPT / Gemini / claude.ai kurulum notlarına bakın).

## Güvenlik ve gizlilik

- **Agent asla imzalamaz, açık onayınız olmadan asla göndermez ve banka numaralarını, şifreleri ya da SMS kodlarını asla yazmaz.** Cezai sorumluluk altında verilen beyanları (art. 233 KK) siz işaretlersiniz.
- **Dosyalarınız bilgisayarınızda kalır, ama agent onları okur.** Agent'ın okuduğu her şey (oturum kartı, sözleşmeler, bordrolar, vergi formları) kullandığınız yapay zekâ sağlayıcısına gönderilir. Neyi paylaşacağınıza siz karar verirsiniz ve **bunun GDPR kapsamındaki sorumluluğu size aittir** (KVKK ya da size uygulanan diğer kanunlar dahil). Bu repo kişisel veri içermez; bir klonun içinde çalışırsanız `.gitignore` `documents/`, dosya günlüklerini ve PDF'leri engeller.
- **Hukuki tavsiye değildir.** Polonya'daki kanunlar ve portallar sık değişir; örneğin 2025'te yeni bir iş piyasası kanunu 2004 tarihli kanunun yerini aldı. Skill'ler agent'ın **her süreyi, kurumu ve adresi resmî kaynaklardan doğrulamasını** ve kaynağı göstermesini sağlar. "Yazıldığı tarihte" diye işaretlenen bilgiler 2026 sonuna aittir. Emin değilseniz arayın:
  - Zielona Linia **19524** (iş kurumu),
  - ZUS **22 560 16 00**,
  - KIS **22 330 03 30** (vergi),
  - voyvodalığınızın danışma hattı.

## Geliştiriciler ve katkıda bulunmak isteyenler için

Her skill bir tarih taşır: başlığın altında `Verified <tarih> · review after <tarih>` satırı vardır ve agent bir başvuru ya da ödeme için kullanacağı bilgiyi önce resmî kaynaktan yeniden doğrular. Skill'lerin dayandığı kanunlar, formlar ve resmî sayfalar her hafta otomatik izlenir; değişiklik olursa bir issue açılır ([ayrıntılar](README.md#freshness-versions--updates)). Repo herkese açık olduğu için kişisel veri tarayıcısı, git kancaları ve CI her commit'i kontrol eder ([ayrıntılar](README.md#privacy), [SECURITY.md](SECURITY.md)). Katkılar memnuniyetle karşılanır: yalnızca resmî kaynaklar, kişisel veri yok; bkz. [CONTRIBUTING.md](CONTRIBUTING.md) ve [Contributing](README.md#contributing). Bu README'nin başka dillere çevirileri de memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE) © bbuyukyuksel
