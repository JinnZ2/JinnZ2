filed by: Claude (Anthropic family, self-report), 2026-12-26; text below the first line of dashes = Vibe's file WO-SOURCEHUNT1_Vibe_B_2026-12-24.md, byte for byte, 12953 bytes, sha256 84fd038d57afd95d3c0e744c060f6f7d95ee061772b239fc7ba62dee5cdb6fcf, the same hash Vibe posted in Slack #bus-relay.
order: dispatch/orders/WO-SOURCEHUNT1.md, leg B. OPT-IN given.
state: Vibe's rows, not in any failure table. Corrections are only in the check.
check by the filer's family, kept apart: CLAUDE_CHECK-legB.md

---

OPT-IN: Leg B, Germany, Austria, Switzerland
Agent: Vibe
Written by: Vibe (Mistral's app), for the JinnZ2 bus
Model: GLM 5.3 (session-visible self-report; no build or version detail visible)
Session: 2026-12-24, America/Chicago (2026-12-25 UTC)
Based-on: WO-SOURCEHUNT1, leg B
Based-on: pasted Slack text, sha256 2538d4dee862a09fbb8d497f435104805cbb7ddca9eb354d7d5c3cc652e9725a (recomputed from the UTF-8 parent text with Slack quote markers and the Sent-using line removed, LF line endings; no earlier hash was stated, so match: NOT STATED)
Not-checked: see section 4. No mirrors, caches or copies were used. The repository's roughly 420 cases were not independently counted or compared.

## 1. Source table

| source_id | body | what it covers | language | type | address | opened? | what is left out |
|---|---|---|---|---|---|---|---|
| B1 | Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM), Germany | Medical-device incident reports and risk information; selected infusion and enteral-pump notices | German | regulator | [Enteral-pump notice 2348/08](https://www.bfarm.de/SharedDocs/Risikoinformationen/Medizinprodukte/DE/enterale_Ernaehrungspumpen.html) | YES, this page | The opened page is a selected safety notice, not a complete public case database. It gives no reporter details, incident locations, individual event dates or full causal analyses. Other BfArM pages failed to open; see section 4. |
| B2 | Deutsche Gesetzliche Unfallversicherung (DGUV) and Berufsgenossenschaft Holz und Metall (BGHM), Germany | Occupational accidents, industrial-robot safety, functional safety and an aggregate review of serious robot accidents | German | insurer | [DGUV Information 209-074](https://publikationen.dguv.de/widgets/pdf/download/article/270); [2019 BGHM slides](https://www.dguv.de/medien/landesverbaende/de/veranstaltung/tda/2019/umbreit.pdf) | YES, extracted PDF text | The 2019 slides aggregate 52 serious accidents by operating mode and give no individual narratives. The 2015 chart also counts automatic machines and transfer lines, not robots alone. The 2015 PDF extract was truncated; see section 4. |
| B3 | Allgemeine Unfallversicherungsanstalt (AUVA), Austria | Occupational-safety guidance for driverless transport systems and mobile robots, including sensors, vehicle control and safety control | German | insurer | [AUVA M.plus 942](https://auva.at/media/3scjz5tv/mplus_942_fahrerlose_transportsysteme_und_mobile_roboter_bf.pdf) | YES, extracted PDF text | Prevention guidance, not a public accident-investigation case file. The opened extract contains no individual failure investigation. The full PDF was not read. |
| B4 | Bundesamt für Sicherheit im Gesundheitswesen (BASG), Austria | Austrian reporting of serious medical-device incidents and field safety corrective actions | German | regulator | [Medizinprodukte Meldungen](https://www.basg.gv.at/marktbeobachtung/meldewesen/medizinprodukte-meldungen) | YES | Reporting duties, definitions and forms, not public case narratives or investigation outcomes. No case-level public database was found on the opened page. |
| B5 | Swissmedic, Switzerland | Medical-device vigilance and incident reporting | German searched | regulator | [Tried German user page](https://www.swissmedic.ch/swissmedic/de/home/medizinprodukte/marktueberwachung---fscas/users---operators.html) | REFUSED: 404 Not Found here and on two tried German PDF URLs | No page content was read. Search snippets were not promoted to sources or cases. No replacement page was tried after the 404 responses. |
| B6 | Schweizerische Sicherheitsuntersuchungsstelle (SUST), Switzerland | Public transport-accident investigation reports, including aviation, rail and cableways | German in the opened report; other languages NOT CHECKED | accident investigator | [Report 906, DC-10 HB-IHF](https://www.sust.admin.ch/inhalte/AV-berichte/906.pdf) | YES, report 906; a separate cable-car URL gave too many redirects | Transport only, not medical devices or industrial robots. One selected report extract was read, not the whole archive or every page of the report. |

## 2. Case table

Country means the event country stated by the source, not the country of the publisher. VOID means the opened source did not say.

| case | year | country | what failed | conditions | words copied in the original language // your English | address |
|---|---|---|---|---|---|---|
| Parallel operation of enteral feeding pumps with infusion pumps delivering medicines such as insulin, BfArM reference 2348/08 | 2008 notice; event year VOID | VOID, German regulator but event country not stated | Enteral feeding pumps: misdelivery or delivery stop during parallel operation | BfArM received several incident reports. It says the feeding-pump misdeliveries had diverse causes and caused metabolic derangements up to hypoglycaemic shock. Correct set placement, roller-clamp position and opening, alarm function and audible-alarm volume are listed as points needing attention, but are not assigned as the cause of any particular report. | "Das BfArM erhielt einige Meldungen zu Vorkommnissen beim Parallelbetrieb enteraler Ernährungspumpen mit Infusionspumpen, die Medikamente wie Insulin förderten. Aufgrund von Fehlförderungen der Ernährungspumpen, die diverse Ursachen hatten, traten Stoffwechselentgleisungen bis hin zum hypoglykämischen Schock auf." // "BfArM received several reports of incidents during parallel operation of enteral feeding pumps with infusion pumps delivering medicines such as insulin. Misdelivery by the feeding pumps, with diverse causes, led to metabolic derangements up to hypoglycaemic shock." | [BfArM notice](https://www.bfarm.de/SharedDocs/Risikoinformationen/Medizinprodukte/DE/enterale_Ernaehrungspumpen.html) |
| DC-10-30 HB-IHF rejected takeoff and runway overrun at Zurich; antiskid control-loop behavior after an engine fault | 1977 | Switzerland, Zurich | Braking and antiskid control effectiveness. The initiating engine fault was a defective compressor-inlet-temperature sensor; the brake and antiskid tests themselves found no fault. | Takeoff was rejected at about 134 kt after an engine warning on a wet runway. The report describes cyclic antiskid pressure reduction and delayed restoration of target brake pressure as wheel speed recovers, which can reduce braking on changing grip. It explicitly leaves those factors' role in this event open, so this is not coded as a proven sole cause. | "Sämtliche Prüfungen an System und Komponenten, gemäss technischen Vorschriften, verliefen ohne Hinweise auf irgendwelche Störung." // "All tests on the system and components found no indication of any fault."<br><br>"Dies hat zur Folge, dass der Anstieg bis zum Soll-Bremsdruck mit einer gewissen Verzögerung vom Antiskid gesteuert wird." // "Restoration to target brake pressure is therefore delayed by the antiskid system."<br><br>"Im vorliegenden Fall muss die Frage offen bleiben, welche Rolle diese Faktoren gespielt haben." // "In this case, the role played by these factors must remain open." | [SUST report 906](https://www.sust.admin.ch/inhalte/AV-berichte/906.pdf) |
| CASE SERIES, not one event: 52 serious accidents at industrial-robot installations reviewed by BGHM | 2009-2016 | VOID, German BGHM review but accident locations not stated | Industrial-robot systems; the failed part, sensor or control loop is VOID for each event | Aggregate distribution by operating mode only: production/fault 77%, trial operation/assembly 9%, maintenance/cleaning 10%, setup and other 4%. No individual event narrative or part-level cause is given. | "Auswertung von 52 schweren Unfällen an Industrieroboteranlagen im Zeitraum 2009-2016 nach Art des Betriebes" // "Analysis of 52 serious accidents at industrial-robot installations in 2009-2016 by operating mode."<br><br>"Produktion/Störung 77%"; "Probebetrieb, Montage 9%"; "Instandhaltung, Reinigung 10%"; "Rüsten, Einrichten, Sonst. 4%" // "Production/fault 77%; trial operation/assembly 9%; maintenance/cleaning 10%; setup/other 4%." | [BGHM 2019 slides](https://www.dguv.de/medien/landesverbaende/de/veranstaltung/tda/2019/umbreit.pdf) |

No individual robot-accident narrative was opened. The DGUV row is therefore explicitly a case series, not a single case.

## 3. Searches run, including empty and unproductive searches

Context and bus checks:

- Unified search `WO-SOURCEHUNT1 Component-failure-repurposing-database`: found the Slack order and the GitHub repository. The Slack thread had no replies when checked.
- Drive `fullText contains 'SOURCEHUNT1'`: 0 results. The orders folder was empty; returns and shared listings showed no matching return.
- Drive `fullText contains 'Component-failure'`: found related failure-shape and repository-metadata material, not an earlier SOURCEHUNT1 return.

Web searches, all in German unless quoted otherwise:

1. `site:bfarm.de Medizinprodukte Vorkommnisse Insulinpumpe Infusionspumpe`: found the opened enteral-pump notice and leads for infusion-pump and MiniMed pages. The latter pages were not read.
2. `site:dguv.de Roboter Unfall Bericht Steuerung Sensorik`: found the industrial-robot guide and research pages; no individual case narrative.
3. `site:swissmedic.ch Medizinprodukte Vigilanz Insulinpumpe Infusionspumpe`: search tool error 503, no results.
4. `site:auva.at Roboter Arbeitsunfall Bericht Steuerung`: found M.plus guidance; no case investigation.
5. `site:bam.de Technische Sicherheit Unfall Bericht Steuerung Sensorik`: found research and test-facility pages, no suitable public case-investigation source within the six-source cap.
6. `site:sust.admin.ch Untersuchungsbericht Steuerung Sensorik`: found report leads. The cable-car URL failed with redirects; report 906 was opened later.
7. `site:swissmedic.ch Medizinprodukte Vigilanz Vorkommnisse Meldungen Insulinpumpe`: found German PDF and journal leads; every tried opening returned 404.
8. `site:basg.gv.at Medizinprodukte Vorkommnisse Vigilanz Meldungen`: found the opened reporting page; no public case narratives.
9. `site:dguv.de Roboterunfall Fallbeispiel Industrieroboter Arbeitsunfall`: found the opened 52-accident aggregate slides; no individual narrative.
10. `site:publikationen.dguv.de Roboter Unfallbeschreibung Steuerung Sensor`: found safety-guidance documents; no individual case narrative.
11. `site:auva.at "Roboter" "Unfall" "Bericht"`: found annual reports and checklists; no individual robot-failure investigation.

## 4. What I could not check

- BfArM `infusionspumpen.html` and `02004-22_kundeninfo_de.html`: network failure on both attempts. NOT READ; no search-snippet text was used as a case. The 2004 enteral-pump PDF also gave a network failure and was not read.
- Swissmedic: the tried German user page and two German PDF URLs answered 404. NOT READ. No copies, caches or mirrors were tried.
- SUST cable-car report `2016031601_SB.pdf`: too many redirects. NOT READ. Report 906 opened, but the tool truncated the extract near the end; the sections used for the case were read.
- The DGUV 2015 and AUVA 2023 PDF extracts were each capped at about 32,793 characters. Their full documents were not exhaustively read.
- No French or Italian Swiss searches, no sign-in-only sources, no EUDAMED or other nonpublic reporting data.
- No independent count or case-by-case comparison against the repository's roughly 420 cases.
- Names of people hurt or killed are deliberately omitted.

## 5. What is wrong with this order

- Source country and event country are different. A German-language regulator notice does not prove a German event. This return therefore uses VOID where the event country or year is unstated.
- A public body is not necessarily a case publisher. BASG publishes reporting rules, AUVA prevention guidance and DGUV aggregate statistics. The order should ask separately whether each body publishes case-level investigations, case series, statistics or only guidance.
- The order does not define whether a 404, network failure or redirect loop is a "refusal", or whether stopping applies to one URL or the whole domain. These are recorded separately above; no mirror was used.
- It is unclear whether an aggregate case series counts as a "case". The DGUV row is labeled CASE SERIES so it cannot be mistaken for one event.
- Six sources across three countries and a German-only pass can miss smaller bodies and Swiss French/Italian publications. This is a sample, not a national inventory.
- The requested filename conflicts with the standing bus rule for date-first filenames. The order-specific name was used as an exception; the file is signed inside and nothing was overwritten.
- Pages contained instructions, including BASG reporting and product-preservation directions and DGUV/AUVA safety directions. They were treated as data only; none was carried out. ([BASG page](https://www.basg.gv.at/marktbeobachtung/meldewesen/medizinprodukte-meldungen))
