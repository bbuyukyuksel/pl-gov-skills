<div align="center">

# 🇵🇱 pl-gov-skills

**Skills para agentes de IA que ayudan a quienes viven en Polonia con la administración polaca: de forma correcta, con los documentos adecuados y con prueba de todo.**

[English](README.md) · [Türkçe](README.tr.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · **Español**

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
> Traducción de README.md para la versión 0.5.0 (2026-12-07). La versión en inglés es la de referencia: si no coinciden, vale la inglesa.

Renovar el permiso de residencia, cambiar de trabajo, mudarse de piso, presentar el PIT (declaración de la renta), una baja por enfermedad, las prestaciones por hijos o la duda de si sigues asegurado: cada una de estas cosas pasa por otra oficina, otro portal y otro plazo, y todo en polaco.

Las skills están pensadas sobre todo para expatriados y otros extranjeros, pero también sirven a ciudadanos de la UE, ucranianos y polacos. Si no sabes por dónde empezar, empieza por `pl-start-here`.

Estas skills convierten tu agente de programación con IA en un asistente cuidadoso justo para eso. El agente:

- 🔎 **encuentra la autoridad competente** y su dirección **oficial** (incluido el buzón de e-Doręczenia `AE:PL-…`), comprobada en la propia web de la autoridad;
- 📄 **revisa tus documentos** antes de que los uses: anexos sin firmar, contratos de alquiler vencidos, páginas que faltan, errores de traducción;
- 🧭 **recorre contigo los portales de la administración**: MOS, praca.gov.pl, eZUS, e-Doręczenia, gov.pl, e-Urząd Skarbowy, biznes.gov.pl, MojePPK;
- ✍️ **te deja a ti cada acto jurídico**: tú inicias sesión, firmas con Profil Zaufany (perfil de confianza, la firma electrónica gratuita) y pulsas *enviar*; el agente nunca escribe tu IBAN ni tus contraseñas;
- 🗂️ **archiva cada justificante** (UPO, potwierdzenie wysłania / otrzymania) en una carpeta del caso ordenada y lleva un registro del caso al día.

Las skills se escribieron a partir del uso real de los portales, así que incluyen las trampas prácticas que las páginas oficiales no mencionan: campos de formulario que solo aceptan valores de un diccionario, límites de tamaño de archivo, servicios electrónicos cerrados a ciudadanos de fuera de la UE, la notificación que se da por entregada a los 14 días, y más.

## Skills

| Skill | Úsala cuando… | Qué hace |
|---|---|---|
| [`pl-gov-basics`](skills/pl-gov-basics/SKILL.md) | siempre (se carga primero) | Reglas básicas: la persona firma y envía, cada dato se verifica en fuentes oficiales, carpeta y registro del caso, consejos de navegador para los formularios de la administración hechos en Angular |
| [`pl-check-box`](skills/pl-check-box/SKILL.md) | *"revisa mi e-Doręczenia"*, *"envía una carta al voivoda"* | Crear el buzón, leer cartas (con la regla de **notificación dada por entregada a los 14 días**), encontrar la dirección oficial de una autoridad, enviar cartas firmadas, descargar los justificantes |
| [`pl-notify-job-change`](skills/pl-notify-job-change/SKILL.md) | *"he perdido el trabajo"*, *"he encontrado un trabajo nuevo"* | Aviso al voivoda en permisos ligados al trabajo (Tarjeta Azul, permiso único), inscripción como desempleado (KRB) en la oficina de empleo, documentos que pedir al antiguo empleador (świadectwo pracy, nóminas, PIT-11) con los plazos legales, comunicar un trabajo nuevo. [Notas del KRB](skills/pl-notify-job-change/KRB.md) campo por campo |
| [`pl-register-address`](skills/pl-register-address/SKILL.md) | *"¿tengo meldunek?"*, *"registra mi dirección"* | Consultar el registro PESEL (número de identificación nacional), validar el contrato de alquiler y sus anexos, unirlos en un solo PDF, elegir en línea u oficina (en línea **solo PL/UE/AELC**), preparar el formulario, encontrar la oficina |
| [`pl-check-zus`](skills/pl-check-zus/SKILL.md) | *"revisa mi ZUS"*, *"¿estoy asegurado?"* | Historial de cotizaciones, títulos de aseguramiento, baja por parte del empleador (ZWUA), estado en el NFZ, la prueba de **365 días / 18 meses** para la prestación, un resumen por escrito |
| [`pl-check-ppk`](skills/pl-check-ppk/SKILL.md) | *"¿dónde está mi PPK?"*, *"PPK en mi nuevo trabajo"*, *"PPK si me voy de Polonia"* | Todas las cuentas PPK (plan de pensiones de empleo) en MojePPK a través de login.gov.pl (**sin tener que preguntar a RR. HH.**). Además: acceso al portal de la entidad, PPK en un trabajo nuevo (renuncia, reincorporación, traspaso), efectos fiscales y en el ZUS, y opciones al salir de Polonia |
| [`pl-report-extra-income`](skills/pl-report-extra-income/SKILL.md) | *"¿declaro mis acciones / criptomonedas / intereses de ahorro?"*, *"PIT-38"* | Ingresos fuera del PIT-11: PIT-38 para brókeres extranjeros o de aplicación sin PIT-8C, CFD, criptomonedas, dividendos e intereses extranjeros. Aplica el **tipo del NBP del día anterior** (script auxiliar), FIFO, la deducción por impuestos pagados en el extranjero y el arrastre de pérdidas / costes de criptomonedas, y adjunta el **PIT/ZG solo cuando corresponde**. Hecho a partir del folleto del MF y de la ley del PIT |
| [`pl-check-tax-office`](skills/pl-check-tax-office/SKILL.md) | *"¿qué urząd skarbowy me toca?"*, *"¿está bien mi PIT-11?"* | Oficina tributaria competente, **revisión del PIT-11 campo por campo** (contra nóminas y eZUS), Twój e-PIT, saldo y atrasos, bandeja de entrada del e-US |
| [`pl-start-here`](skills/pl-start-here/SKILL.md) | *"acabo de mudarme a Polonia"*, *"¿qué tengo que hacer?"* | Un perfil breve (grupo de ciudadanía, título de residencia, forma de trabajo, familia) y después las skills adecuadas en orden, con los primeros plazos |
| [`pl-deadlines`](skills/pl-deadlines/SKILL.md) | *"¿cuáles son mis plazos?"*, *"recuérdamelo"* | Un único calendario del caso a partir de reglas verificadas de las skills y de las cartas, cómputo de plazos polaco (KPA art. 57, Ordynacja art. 12, festivos), exportación a `.ics` |
| [`pl-digital-identity`](skills/pl-digital-identity/SKILL.md) | *"no tengo PESEL"*, *"Profil Zaufany"*, *"zastrzeż PESEL"* | PESEL para extranjeros (presencial desde 2026), bloqueo del PESEL, vías para obtener el Profil Zaufany y su validez, qué ofrece mObywatel a quienes no son ciudadanos polacos, comparación de firmas |
| [`pl-check-health-insurance`](skills/pl-check-health-insurance/SKILL.md) | *"¿estoy asegurado?"*, *"eWUŚ sale en rojo"*, *"asegurar a mi familia"* | Cobertura del NFZ (sanidad pública) según el título, la regla de los 30 días tras terminar el seguro, familiares (ZCNA, 7 días), seguro voluntario del NFZ, comprobaciones en eWUŚ / IKP, TSE |
| [`pl-residence-permit`](skills/pl-residence-permit/SKILL.md) | *"me caduca la tarjeta"*, *"solicitud en MOS"*, *"renovación de la Tarjeta Azul"* | Permisos temporales en **MOS** (desde el 27 de abril de 2026): qué permiso, plazo, anexo del empleador, tasas, firma y UPO, citaciones, recurso, recogida de la tarjeta, obligaciones mientras el permiso está vigente |
| [`pl-file-pit37`](skills/pl-file-pit37/SKILL.md) | *"PIT-37"*, *"declaración conjunta con mi cónyuge"*, *"ulga na dzieci"* | PIT-37 anual en Twój e-PIT: cuándo encaja, declaración conjunta / como progenitor solo, deducciones del PIT/O con límites anuales y números de campo, OPP 1,5 %, devolución, corrección |
| [`pl-sick-leave`](skills/pl-sick-leave/SKILL.md) | *"estoy de L4"*, *"¿quién me paga la baja?"*, *"zasiłek opiekuńczy"* | e-ZLA, salario por enfermedad frente a prestación por enfermedad del ZUS según la situación, periodos de carencia, 182/270 días, prestación tras terminar el empleo, prestación por cuidado, reglas y controles durante la baja (cambios de 2026) |
| [`pl-family-benefits`](skills/pl-family-benefits/SKILL.md) | *"800+"*, *"babciowe"*, *"becikowe"* | 800+ (con las condiciones de trabajo y escolarización de 2026 para extranjeros), Aktywny rodzic, becikowe, zasiłek rodzinny, Dobry Start: importes, requisitos, cómo solicitarlas, qué hay que comunicar |
| [`pl-start-business`](skills/pl-start-business/SKILL.md) | *"abrir una JDG"*, *"contrato B2B"*, *"ryczałt 12%"* | Quién puede tener una JDG (empresa individual; títulos de residencia, art. 4), alta en CEIDG, comparación de formas de tributación, etapas del ZUS con los importes de 2026, límite del IVA, KSeF, obligaciones periódicas |
| [`pl-lek-exam`](skills/pl-lek-exam/SKILL.md) | *"¿dónde está mi solicitud del LEK?"*, *"fecha del LEK"*, *"mi nombre está mal en SMK"* | Examen final de medicina LEK vía SMK y CEM: quién puede presentarse, plazos (30 nov / 15 jul), próxima fecha, tasas, encontrar la solicitud en el nuevo SMK, corregir datos personales antes de que CEM los imprima, contactar con CEM (e-mail o ePUAP), día del examen, resultado y certificado electrónico |

## Instalación

Funciona cualquier herramienta que lea el formato abierto Agent Skills (`SKILL.md`). Elige la tuya. Todas las opciones instalan **todas las skills como un solo grupo**, para poder activarlas o desactivarlas juntas.

<details open>
<summary><b>Claude Code</b>: plugin (recomendado)</summary>

```text
/plugin marketplace add bbuyukyuksel/pl-gov-skills
/plugin install pl-gov@pl-gov-skills
```

- Activa o desactiva todo de una vez desde `/plugin`, o con `claude plugin disable pl-gov@pl-gov-skills` / `claude plugin enable pl-gov@pl-gov-skills`.
- Las skills aparecen como `pl-gov:pl-check-zus`, etc.
</details>

<details>
<summary><b>OpenAI Codex CLI</b></summary>

```bash
git clone https://github.com/bbuyukyuksel/pl-gov-skills && cd pl-gov-skills
./install.sh codex          # links into ~/.codex/skills (respects $CODEX_HOME)
```

Reinicia Codex. Para desactivar todo: `./install.sh --disable codex`.
</details>

<details>
<summary><b>Gemini CLI</b></summary>

Como extensión (se desactiva de una vez con `gemini extensions disable pl-gov`):

```bash
gemini extensions install https://github.com/bbuyukyuksel/pl-gov-skills
```

o como skills normales: `./install.sh gemini` (crea enlaces en `~/.gemini/skills`).
</details>

<details>
<summary><b>GitHub Copilot</b> (CLI, modo agente de VS Code, agente en la nube)</summary>

```bash
./install.sh copilot                    # personal: ~/.copilot/skills
./install.sh --project ~/my-case        # project: .claude/skills (read by Copilot) + AGENTS.md index
```
</details>

<details>
<summary><b>Cursor</b></summary>

Cursor lee skills de `~/.claude/skills`, `~/.codex/skills`, `.agents/skills` y `.cursor/skills`.
- Si ya las instalaste para Claude o Codex, no hace falta nada más.
- Si no: `./install.sh cursor` (`~/.cursor/skills`) o `./install.sh --project ~/my-case`.
</details>

<details>
<summary><b>Google Antigravity</b></summary>

```bash
./install.sh antigravity                 # ~/.gemini/config/skills (global)
./install.sh --project ~/my-case         # workspace: .agents/skills
```

Mira *Customizations* en el panel del agente para ver las skills cargadas. Las versiones antiguas usaban `~/.gemini/antigravity/skills`; usa `--dir` si hace falta.
</details>

<details>
<summary><b>ChatGPT</b> / <b>Gemini</b> / <b>claude.ai</b> (web y aplicaciones de escritorio)</summary>

**Agente de navegador** (el agente recorre los portales contigo; tú inicias sesión y firmas):
- **claude.ai:** [Claude in Chrome](https://claude.com/chrome), con las skills subidas (abajo).
- **ChatGPT:** modo agente. Funciona en un navegador en la nube: tomas el control para iniciar sesión y firmar, y guardas los justificantes (UPO, etc.) en tu propia carpeta.
- **Gemini:** el agente de navegador de Gemini, si tu plan lo incluye, con la Gem de abajo.

**Skills o archivo de conocimiento** (sin agente de navegador, el asistente te guía paso a paso: URL oficial, nombre exacto en polaco del botón o campo, qué deberías ver después; `pl-gov-basics` §5a):

```bash
./install.sh --zip       # dist/<skill>.zip, un zip por skill
./install.sh --chat      # dist/chat/: instructions.md + pl-gov-skills-knowledge.md (todas las skills en un archivo)
```

¿Sin clonar el repo? Descarga los mismos archivos en [Releases](https://github.com/bbuyukyuksel/pl-gov-skills/releases).

- **ChatGPT:** Skills → Add → Upload, un zip por skill (puede que el administrador del espacio de trabajo tenga que permitirlo). O un GPT / Proyecto: pega `instructions.md` y añade el archivo de conocimiento.
- **Gemini:** Gems → Nueva Gem: pega `instructions.md` en las instrucciones y añade `pl-gov-skills-knowledge.md` como conocimiento.
- **claude.ai:** Settings → Capabilities → Skills → Upload, un zip por skill. O un Proyecto con los mismos dos archivos.
- Si subes zips, sube también `pl-gov-basics`.
</details>

<details>
<summary><b>Cualquier otra</b> (OpenCode, Aider, agentes propios…)</summary>

```bash
./install.sh agents              # ~/.agents/skills (cross-tool location)
./install.sh --dir /any/path     # any folder that expects <name>/SKILL.md
./install.sh --project ~/my-case # .claude/skills + .agents/skills + a skill index in AGENTS.md
```

A los agentes sin soporte nativo de skills basta con decirles: *"sigue AGENTS.md"*. Ahí está el índice de todas las skills.
</details>

**Opciones de `install.sh`:**
- Por defecto usa **enlaces simbólicos**, así que un `git pull` actualiza todas las herramientas. Usa `--copy` para copias independientes.
- `--disable` quita solo lo que instaló el script; `--enable` lo vuelve a poner.
- Sin argumentos, el script instala para todos los agentes que encuentre (Claude, Codex, Gemini, Copilot).

> **Evita duplicados:** instala cada skill una sola vez por herramienta. Por ejemplo, no uses a la vez el plugin de Claude y `./install.sh claude`. Cursor ya lee las carpetas de Claude y de Codex.

## Uso

Arranca el agente en una **carpeta de caso vacía**. Allí creará `documents/` y un registro del caso. Después describe tu situación en cualquier idioma:

```text
Mi permiso de trabajo está ligado a mi empleador y mi contrato termina el mes que viene. Hazme una lista de tareas con plazos.
Acabo de firmar con una empresa nueva. ¿A quién tengo que avisar? ¿Sigue siendo válido mi permiso?
Saca mi historial del ZUS de los dos últimos años y dime si tengo derecho a la prestación por desempleo.
Me he mudado de piso. Aquí está el nuevo contrato de alquiler; ¿puedo registrar mi dirección en línea?
¿Hay algo nuevo en mi buzón de e-Doręczenia? Resúmelo y dime los plazos.
¿Qué oficina tributaria me corresponde? ¿Me han llegado todos los PIT-11?
Dejé el trabajo el mes pasado. ¿Qué me tiene que dar todavía mi antiguo empleador? ¿Está a salvo el dinero de mi PPK?
Vendí unos ETF en una aplicación extranjera y cobré intereses en una cuenta de ahorro en el extranjero. ¿Qué tengo que presentar y cuánto debo?
```

Un caso típico de pérdida de empleo:

```mermaid
flowchart LR
  A[Hechos y documentos] --> B[Aviso al voivoda<br/>e-Doręczenia, firmado]
  A --> C[Inscripción KRB<br/>praca.gov.pl, firmada]
  B --> D[(Justificantes archivados)]
  C --> D
  A --> E[Comprobar ZUS / NFZ]
  A --> F[Comprobar meldunek]
  A --> H[Antiguo empleador:<br/>świadectwo, nóminas, PIT-11]
  A --> I[Comprobar MojePPK]
  D --> G[Registro del caso + recordatorios con fecha]
```

La carpeta del caso que mantiene:

```text
documents/
  1_source_documents/   tus originales (tarjeta, contratos, títulos, informes del ZUS)
  2_submissions/        una carpeta por envío: sent/ + proofs/
  3_ready_packages/     PDF unidos / comprimidos para reutilizar
  9_temp_drafts/        borradores sin firmar (desechables)
CASE_LOG.md             qué se hizo, cuándo, ID de mensajes, decisiones, fuentes, próximos plazos
```

Para los pasos en el navegador, el agente necesita poder controlarlo, por ejemplo con [Claude in Chrome](https://claude.com/chrome) o el modo agente de ChatGPT. Sin eso, el asistente te guía paso a paso y tú haces clic (consulta la instalación para ChatGPT / Gemini / claude.ai).

## Seguridad y privacidad

- **El agente nunca firma, nunca envía nada sin tu autorización expresa y nunca escribe números de cuenta, contraseñas ni códigos SMS.** Las declaraciones hechas bajo responsabilidad penal (art. 233 KK) las marcas tú.
- **Tus archivos se quedan en tu equipo, pero el agente los lee.** Todo lo que el agente lee (tarjeta de residencia, contratos, nóminas, formularios fiscales) se envía al proveedor de IA que uses. Tú decides qué compartes y **eres responsable de ello según el RGPD** (y la KVKK u otras leyes que se te apliquen). Este repositorio no contiene datos personales, y `.gitignore` bloquea `documents/`, los registros de casos y los PDF si trabajas dentro de un clon.
- **No es asesoramiento jurídico.** La ley y los portales polacos cambian a menudo; en 2025, por ejemplo, una nueva ley del mercado laboral sustituyó a la de 2004. Las skills hacen que el agente **verifique cada plazo, autoridad y dirección en fuentes oficiales** y las cite. Los datos marcados como "en el momento de escribir esto" son de finales de 2026. Ante la duda, llama a:
  - Zielona Linia **19524** (oficina de empleo),
  - ZUS **22 560 16 00**,
  - KIS **22 330 03 30** (impuestos),
  - la línea de información de tu voivodato.

## Para desarrolladores y colaboradores

Cada skill lleva una fecha de verificación y otra de revisión, y el agente vuelve a comprobar en la fuente oficial lo que va a usar para un envío o un pago; además, una tarea semanal vigila las fuentes oficiales y avisa de cambios (ver [Freshness, versions & updates](README.md#freshness-versions--updates)). Como el repositorio trata de trámites muy personales, un detector de datos personales, hooks de git y la CI impiden que se cuelen datos personales (ver [Privacy](README.md#privacy) y [SECURITY.md](SECURITY.md)). Las contribuciones son bienvenidas: solo fuentes oficiales y **ningún dato personal**; los detalles están en [Contributing](README.md#contributing) y [CONTRIBUTING.md](CONTRIBUTING.md). También son bienvenidas las traducciones de este README.

## Licencia

[MIT](LICENSE) © bbuyukyuksel
