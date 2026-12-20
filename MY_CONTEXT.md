# Můj pracovní kontext

Poslední aktualizace: 2026-12-20

> Značky: ⚠ = předpoklad k ověření · ❓ = chybí, doplň. Po vyřešení značku smaž.
> U stavů je v závorce datum, ke kterému údaj platí.

## Kdo jsem

- Jméno: David (oslovení: Dave)
- Role: jednatel a technický zakladatel; ve firmě jsem zároveň jediný zaměstnanec
- Organizace: vlastní s.r.o. – SenTable s.r.o. (100% podíl) ⚠ ověř, zda pod ní běží všechny níže uvedené projekty
- Odpovědnost: všechno od zadání po dodávku – vývoj softwaru (web a PWA), computer vision a ML, právně-technická agenda, provoz firmy. Aktuálně hlavně MetroView, AI Vision (mobilní ALPR) a automat na vymáhání pohledávek.

## Jak se mnou spolupracovat

- Piš česky. Technické názvy ponech v původním znění. Anglické materiály čtu bez problému, nepřekládej je.
- Tykej mi. Tón přímý a neformální; suchý humor a ironie jsou vítány, pokud nejdou na úkor věcnosti.
- Začni výsledkem nebo doporučením. Podrobnosti přidej podle potřeby, od přehledu k detailu.
- Upozorni na chybné předpoklady a vysvětli důležité kompromisy. Než se k něčemu technicky zavážu, chci vidět varianty.
- Rozlišuj ověřené informace, předpoklady a otevřené otázky.
- Pokud chybí informace, která mění výsledek, zeptej se.
- Zkratky a žargon při prvním výskytu rozepiš. V přehledových dokumentech a prezentacích ale technické detaily (architektura, cesty k souborům, vzorce) ponech.

## Co teď řeším

| Priorita | Cíl | Aktuální stav | Další krok | Termín |
|---|---|---|---|---|
| 1 | MetroView v1 v ostrém provozu: VOZY, B1ET, BTM, čištění, opravy rámečků, sklad, výkazy | Zadání hotové, kickoff v Cursoru proběhl 17. 12. 2026, agent staví po fázích a já je reviduji. Dodané výchozí tabulky: B1ET (stav k 1. 12.), BTM (stav k 15. 12.). (k 19. 12. 2026) | Import reálných dat do živé Supabase (stávající obsah přepsat) a review fáze. U provozovatele MetroZoom API vyžádat stabilní ID řádku a pole s typem objednávky. | ❓ (nabízí se řádný termín 1.–3. 1. 2027; BTM fólie se lepí už od 27. 12.) |
| 2 ⚠ | AI Vision: dokončit Fázi 1 – hardwarový smoke test na Raspberry Pi | Software hotový, 47 testů prochází v simulaci, čeká se na ověření na Pi. Plochý kabel kamery č. 1 je propálený (29. 10. 2026) – ověř, zda už je vyměněný. (k 3. 12. 2026) | Vyměnit kabel, nasadit skriptem `scripts/Faze1-nasazeni.command`, ověřit na Pi. Potom Fáze 2 (dataset baseline). | ❓ |
| 3 ⚠ | Pohledávky: fronta přihlášek do insolvencí a výzev na základě lustrace ISIR | Hotové `isir_triage.py`, `isir_monitor.py`, kompletní tabulka plateb a vstup pro lustraci `dluznici_triage.csv`. (k 21. 9. 2026) | Spustit lustraci (~65 min) a nahrát `vysledky.csv`; z něj vznikne fronta přihlášek a seznam spisů k vytažení. | Průběžně; přihláška pohledávky má lhůtu 2 měsíce |

Pořadí priorit 2 a 3 je odhad podle poslední aktivity ⚠.

- Hlavní překážka: MetroView závisí na provozovateli MetroZoom API (stabilní ID řádku, typ objednávky) a na finálním znění smlouvy (počty fotek, práh BAL/BALX). U pohledávek chybí data smluv: zhruba 800 spisů je naskenovaných, zbytek je netříděná papírová hromada. Průřezově: kapacita, všechno jde přes jednoho člověka ⚠.
- Otevřené rozhodnutí: Pohledávky – segment pod 5 000 Kč (940 smluv) odepsat, nebo prodat; zda správa portfolia vyžaduje licenci ČNB. AI Vision – zakončení v autě: tablet, nebo dotykový displej přes HDMI + USB (v praxi zatím telefon kabelem přímo do Pi) ⚠.
- Mimo aktuální rozsah: MetroView – kapacita VOZY (až fáze 2). CogniTrainee – admin portál (samostatný projekt). AI Vision – výměna GNSS modulu za LC29H s RTK (jen pokud ji vynutí terénní měření ve Fázi 6) a spínání IR přísvitu z GPIO. Pohledávky – konverzační AI v autodialeru (nejdřív prostý DTMF) a věřitelské insolvenční návrhy (zamítnuto). Glide (opuštěno, nevracet se). Hobby dílna (3D tisk, CNC) není pracovní kontext.

## Projekty a odpovědnosti

### MetroView

- Účel: Evidence a řízení instalací reklamy v pražském metru (VOZY, B1ET, BTM) včetně fotodokumentace, výkazů, skladu a oprav rámečků. Nahrazuje Glide a excelové tabulky. Uživatelé: instalační party v terénu, supervizor, admin.
- Moje role: Vlastník zadání a Admin. Rozhoduji o pravidlech (termíny, počty fotek, ceny), dodávám data a znění smlouvy, reviduji práci agenta po fázích.
- Vlastník a spolupracovníci: Já. Stavbu dělá agent v Cursoru („Grok Build“), zadání a review Claude. Externě: BigBoard (zadavatel objednávek) a provozovatel portálu MetroZoom.
- Rozsah: První verze = VOZY, B1ET (včetně automatické alokace do sítí), BTM, čištění, opravy rámečků ve vozech, sklad, výkazy k 1. a 16. dni měsíce. Role Admin / Supervisor VOZY / Crew. Musí být rychlá i na starých telefonech a fotka 1600×1200 jde rovnou z fotoaparátu.
- Podklady: Kód jen na GitHubu (žádný mirror), pracovní kopie `CODE/metroview` na Macu ⚠ ověř plnou cestu. Zadání pro Cursor + `kickoff.md`. Data: hostovaná „živá Supabase“. Objednávky: MetroZoom API (VOZY, B1ET) a Google Drive sheet „Railreklam“ (BTM).

### AI Vision (mobilní ALPR)

- Účel: Zařízení na střechu vozidla, které za jízdy čte registrační značky zaparkovaných aut a ukládá je s polohou a časem. Zakázka pro kolegu.
- Moje role: Návrh hardwaru i softwaru, trénink modelu, dodávka, cena a smluvní rámec.
- Vlastník a spolupracovníci: Já jako dodavatel, kolega jako odběratel. Agenti: Claude; Warp (jeho práce je ve větvi `warp-ostreni`, neslučovat).
- Rozsah: Šest fází – hardwarový smoke test, dataset baseline, OCR recognizer, Hailo deployment, end-to-end zařízení, terénní validace. Hardware V1 je rozhodnutý: Raspberry Pi 5 + Hailo-10H, 2× Arducam B0270 (IMX477), GNSS L76K, IMU BNO085, UPS X1201, USB SSD 2 TB.
- Podklady: `/Users/obelix/CODE/AI-vision`, GitHub `libigerd/AI-vision` (privátní). Zadání: `AI_Vision_Master_Prompt.md`. Rozhodnutí: `DECISIONS.md`. Data (videa, datasety, CVAT) na externím disku LaCie.

### Automat na vymáhání pohledávek

- Účel: Zpracovat portfolio zhruba 8 600 drobných postoupených pohledávek (asi 7 600 dlužníků) levně a co nejvíc automaticky: triage, hlídání insolvencí, přihlášky, výzvy, platební rozkazy.
- Moje role: Vlastník portfolia. Rozhoduji o strategii a podání si dělám sám, bez advokáta.
- Vlastník a spolupracovníci: Já; Claude na analýzy a skripty.
- Rozsah: Lustrace a denní monitoring ISIR, přihlášky pohledávek, předžalobní výzvy (§ 142a OSŘ) a EPR, evidence plateb, vytěžování skenů smluv. Později autodialer (Asterisk/FreeSWITCH na českém VPS). Hlídat: GDPR/DPIA, AI Act čl. 50, promlčení (bez stavění lhůt většina neplacených pohledávek zhruba 2024–2027).
- Podklady: Google Drive složka `vymahani` (soupis, výpisy, `novy_ucet`). Skripty `isir_triage.py`, `isir_monitor.py`, `extract_smlouvy.py`. Tabulka plateb `platby_KOMPLET_v2.xlsx`.

### CogniTrainee

- Účel: Aplikace pro včasnou detekci demence a trénink paměti pro seniory (testy + hry). České UI, tablet a desktop, offline-first PWA.
- Moje role: Vývoj frontendu (přestavba do Angularu). Změny obsahu testů (věty, obrázky, časování) schvaluji já.
- Vlastník a spolupracovníci: ❓ doplň (včetně toho, kdo vlastní Python GPU analysis server).
- Rozsah: 6 testů a 6 her. Zbývá integrace Python GPU serveru přes REST i WebSocket a hlasové navádění přes ElevenLabs. Admin portál sem nepatří. (k 22. 9. 2026)
- Podklady: `/Users/obelix/AngularApp/cognitrainee`, `/Users/obelix/AngularApp/HANDOFF_PROMPT.md`. Zdroj pravdy pro chování testů a her: uživatelský manuál (PDF, kap. 5). Angular 21, Supabase (EU Frankfurt), GitHub → Vercel.

### WheelApp

- Účel: PWA s mapou bezbariérovosti Prahy pro lidi na vozíku (wheelapp.cz).
- Moje role: Autor a vývojář.
- Vlastník a spolupracovníci: Já ⚠.
- Rozsah: React/TypeScript, Vite, Tailwind, Vercel. Otevřené: iOS Safari safe-area a běh v pravém standalone PWA režimu. (k 9. 9. 2026)
- Podklady: ❓ doplň repozitář.

### Detekce přechodů pro chodce

- Účel: Computer vision pipeline, která najde a klasifikuje přechody na snímcích z Mapillary (~14 000 snímků).
- Moje role: Autor a vývojář.
- Vlastník a spolupracovníci: Já ⚠.
- Rozsah: Klasifikace přes VLM hotová jako skript; dál validace v CVAT a fine-tuning YOLO pro Jetson Orin Nano. (k 8/2026)
- Podklady: `vlm_classifier.py`, dataset `master.csv` + `tiles/`. ❓ doplň repozitář.

### Firma a vzdělávání

- Firma: účetnictví, daně, smlouvy, korporátní a právní záležitosti řeším jako jednatel sám. Podklady: ❓ doplň.
- Kurz „AI architektura v praxi“ a repozitář `AI_agents` (Python, agentic loop s tool use, GitHub Codespaces) – učení a experimenty ⚠.

## Nástroje a zdroje informací

| Účel | Nástroj nebo umístění | Relevantní odkaz či identifikátor |
|---|---|---|
| Úkoly | ❓ centrální správce úkolů nemám doložený | Zatím stavové soubory v projektech: `kickoff.md`, `DECISIONS.md`, `HANDOFF_PROMPT.md` |
| Dokumentace | Markdown v repozitářích, Google Drive | `AI_Vision_Master_Prompt.md`, zadání pro Cursor, složka `vymahani`, sheet „Railreklam“ |
| Komunikace | E-mail ⚠, chat ❓ | Objednávky BTM z e-mailu se propisují do sheetu „Railreklam“ |
| Kód a výstupy | GitHub (účet `libigerd`), lokálně na Macu | `/Users/obelix/CODE/…`, `/Users/obelix/AngularApp/…` |
| Data a hosting | Supabase, Vercel, Google Drive, externí disk LaCie | „živá Supabase“ (MetroView), EU Frankfurt (CogniTrainee) |
| Vývoj a AI | Cursor (hlavní IDE), Claude, Warp, Ollama + Qwen2.5-Coder 32B (offline) | Figma přes MCP, ElevenLabs (placený účet) |

Pro stav úkolů používej stavové soubory daného projektu (viz řádek Úkoly); u AI Vision seznam fází.
Pro platná rozhodnutí používej: AI Vision – `DECISIONS.md` a `AI_Vision_Master_Prompt.md`; MetroView – zadání pro Cursor a znění smlouvy; CogniTrainee – uživatelský manuál.
Při rozporu zdrojů upozorni na rozdíl a uveď jejich data. Pevná pravidla přednosti: v MetroView má smlouva přednost před exporty a údaji z portálu („počet foto“ a „cena“ z API ignoruj); v CogniTrainee má manuál přednost před klinickou studií.

## Pravidla pro akce asistenta

- Samostatně můžeš: číst podklady, analyzovat, navrhovat varianty, psát a revidovat kód, připravovat dokumenty, skripty a lokální commity.
- Výslovný souhlas potřebuji před: odesláním zprávy nebo e-mailu, jakýmkoli podáním k soudu či úřadu, zápisem do produkčních dat (živá Supabase), mazáním souborů, změnou obsahu testů v CogniTrainee a změnou rozhodnutého hardwaru V1 u AI Vision. Push do GitHubu dělám sám.
- Dodržuj tato omezení:
  - MetroZoom API je ostrá verze: jen čtení a opatrně. Funguje pouze z ČR.
  - Hodnoty, které se mohou změnit (počty fotek, prahy, ceny, termíny), patří do tabulek jako parametry, nikdy do kódu.
  - Ceník v MetroView vidí a upravuje jen Admin.
  - Neměň Python GPU analysis server (CogniTrainee) ani archiv `ai-vision_old` na disku LaCie.
  - Osobní údaje dlužníků neopouštějí projekt pohledávek (GDPR).
  - Rozpočet: ❓ doplň.
- Podrobné pracovní postupy najdeš v: `AI_Vision_Master_Prompt.md` (AI Vision), zadání pro Cursor + `kickoff.md` (MetroView), `HANDOFF_PROMPT.md` (CogniTrainee).

## Slovník a přiřazení témat

| Pojem nebo zkratka | Význam v mém kontextu | Odpovědný tým či projekt |
|---|---|---|
| VOZY | Reklamní rámečky ve vozech metra; kampaň = trasa + typ plochy + počet kusů | MetroView |
| B1ET | Rámečky B1 70×100 u eskalátorů, seskupené do sítí po 50; rezervní síť č. 21 | MetroView |
| BTM | Plochy vázané na konkrétní místo: balustrády, tunely, metropostery, wallboardy | MetroView |
| BAL / BALX | Balustráda pod 31 m² / od 31 m² (práh je parametr) | MetroView |
| Součet ploch | Pravidlo BTM: víc balustrád na jednom eskalátoru se stejným úkonem a dnem se při součtu nad 31 m² účtuje jako BALX | MetroView |
| Řádný / mimořádný termín | Řádný = 1.–3. a 16.–18. den v měsíci; cokoli mimo je mimořádný (dražší) | MetroView |
| Výkaz | Podklad k fakturaci, posílá se k 1. a 16. dni měsíce | MetroView |
| Plnič | Autoreklama vyplňující prázdné rámečky B1ET; nefotí se | MetroView |
| MetroZoom | Portál a API s objednávkami pro VOZY a B1ET | externí provozovatel |
| Railreklam | Google Drive sheet s objednávkami BTM; kódy MF (nová instalace), DE (deinstalace), FO (přefocení), MP (výměna motivu), PRODL (prodloužení) | MetroView |
| Crew / Supervisor / Admin | Role v MetroView: parta v terénu / schvaluje VOZY / vše včetně ceníku | MetroView |
| ALPR (ANPR) | Automatické čtení registračních značek | AI Vision |
| D-0xx | Číslované rozhodnutí v `DECISIONS.md` | AI Vision |
| ISIR | Insolvenční rejstřík; zdroj pro lustraci a monitoring | Pohledávky |
| Přihláška | Přihláška pohledávky do insolvence, lhůta 2 měsíce | Pohledávky |
| EPR | Elektronický platební rozkaz | Pohledávky |
| Triage A–D | A aktivní insolvence, B promlčení do 180 dní, C nejspíš promlčeno, D běžný postup | Pohledávky |

## Údržba kontextu

Aktualizuj tento soubor při změně priorit, role nebo odpovědností.
U časově omezených údajů uveď datum platnosti.
Podrobnou historii a rozsáhlé seznamy udržuj v odkazovaných dokumentech.
Stavy projektů starší než 30 dní ber jako neověřené a před použitím se zeptej.
