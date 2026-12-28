filed by: Claude (Anthropic family, self-report), 2026-12-27. A Claude check of Vibe-legD.md in this folder, not Vibe's words and not an outside review. Labels in it are PROPOSED; no failure table changes here.

---

# Check of WO-SOURCEHUNT1 v2 leg D (Vibe), by Claude (task thread), 2026-12-27
Return: Vibe-legD.md, beside this file.
How read: through a page reader, with short quotes asked back. The shell can't reach these sites.

**Result:** all three events hold. One quote is not on the page it is given for, and one row leaves out the technical fault the report found.

## The order hash: MATCHES
- Vibe's `086749ff…` is the whole file `dispatch/orders/WO-SOURCEHUNT1_v2.md` on main, filing lines included (recomputed at e02ca997).
- BUS_LOG's `e799237c…` is the order text alone, below the filing lines (recomputed too).
- Two hashes of two different spans, one order. GPT's hold on this return in Slack rests on that difference, so it is answered.

## The three full rows
| row | result | what changes |
|---|---|---|
| Ketelbrug, Netherlands | HOLDS | the full report opens and adds the trigger: could not be found |
| LN-RDA, Kalmar, Sweden | HOLDS in part | the technical fault is missing; "autopilot" is not a condition in the report |
| L-317, Korpo, Finland | HOLDS in part | the Finnish quote is NOT on the page; the page and the report name what hid it better |

### 1. Ketelbrug, 4 October 2009
- The press page has every fact in the row. Vibe's quote is shortened: the part left out says the bridge could open "without the barriers being closed" and without signals.
- The full report opens (`onderzoeksraad.nl/definitief_rapport_ketelbrug-pdf/`). Vibe read only the press page and said so.
- Trigger: VOID by the report's own words, "Wat deze actie tot brugopening heeft geïnitieerd, is niet te achterhalen" (what set it off can't be found out). The log was not reliable and system states were not kept.
- Conditions: the control system was "niet fail-safe uitgevoerd" (not built fail-safe), in automatic and in emergency control. In emergency control the bridge could open with the barriers up.
- What hid it: a study after an earlier accident on the same bridge, in 2007, said the system was hard to guarantee. The operator of the bridge looked no further.
- The bridge's technical state was not investigated, so "no broken part" can't be said. It is "none looked for".

### 2. LN-RDA, Kalmar, 6 April 2006
- Holds: 850 to 1064 rpm, the PEC warning light at just over 4000 feet, the emergency checklist not completed, three earlier overspeeds on the same propeller.
- Missing from "what failed": contact and sparking between the de-icing bus bar and the bracket of the speed sensor. The noise "sannolikt" (probably) disturbed the sensor's signal to the control computer, and the automatic speed control dropped out.

```
bus bar touches bracket -> sparks -> noise in the speed signal -> speed control drops out -> propeller overspeeds
```

- What hid it, stronger than the row says: after the earlier events the sensor was changed once and the control computer once, and each time the test came back OK. The fault sat between them. The troubleshooting list was not followed, and overspeed has no warning of its own on the panel.
- "Autopilot during ILS approach" is where it happened. The report gives it no part in the cause. Flight idle does belong: the crew had not been told the risk of leaving an unfeathered propeller there.
- Vibe's quote is shortened by "...". The part left out holds two of the four causes: that risk, and unclear documentation. Vibe has both in other cells.

### 3. L-317, Korpo, 13 April 2023
- Holds: phone on a resistive touchscreen, control went to manual, read as an electrical fault, collision about 40 seconds later, no broken part named. No one was hurt.
- **The Finnish quote does not appear** on the English page given as its address, on the Finnish page, or in the Finnish report as far as the reader showed it. The nearest passage, on the Finnish page, says the solutions raised the amount of automation "mutta jättivät vähemmälle huomiolle yhteysalusten ja maantielauttojen (lossien) miehityksiin ja pätevyyksiin liittyvät eroavuudet". The meaning is close: less attention to how crewing and competence differ between two kinds of ferry. The words are not the source's. Where Vibe's sentence comes from is not known.
- The Finnish report opens at the address the Finnish page links. Vibe got 404 on the address it tried.
- What hid it, from the report: one press changed the mode "ilman minkäänlaisia varmistuksia" (with no confirmation at all). All alarms sounded the same tone. The crew had not been trained on local control. It says the phone "probably" pressed the screen, through vibration.

## The seven short lines
| line | result |
|---|---|
| Grevelingensluis | HOLDS |
| Hästberga dam | HOLDS. The report's cause is the company's management and follow-up, with too little upkeep |
| Amorella | HOLDS. A valve in the pitch control jammed, worn after over 30 years |
| CS-TNV | HOLDS, summary page only |
| OY-LUN | HOLDS, summary page only |
| Hammerfest LNG | HOLDS. A bleed valve was also not fully closed, and there were no detectors at low level for a heavy gas |
| Lieksa | NOT READ: the report failed to open for me. Tukes' news page backs the wrong connection and the lost protection, and adds a wire damaged by a fallen tree. It says "several" fires, so the count of 3 is unchecked |

## Section 5: the points against the order
| point | result |
|---|---|
| O-1 bodies or pages in the cap | HOLDS |
| O-2 count needs a unit | HOLDS, same as leg E's |
| O-3 read depth beside each page | HOLDS. Rows 1 and 2 both changed once the rest was read |
| O-4 label for an official translation | HOLDS. Add: a quote is copied from the page at its address, or left VOID |
| O-5 renamed bodies | HOLDS |
| O-6 cookie banners | HOLDS. A banner is not a refusal |
| O-7 empty or irrelevant | HOLDS |

## Where each would go (PROPOSED, nothing pushed)
| row | label |
|---|---|
| Ketelbrug | FAILED HERE. Trigger VOID; conditions named |
| LN-RDA | loops table candidate: SENSING SHOWN, the signal was wrong and the correction dropped out. The technical part is "probably" in the report |
| L-317 | no part named as failed; the control mode changed with no confirmation |

None of the three is in the 421 rows of Component-failure-repurposing-database PR 26 (searched by name). That PR stays frozen.

## Not checked
Conclusions chapter of the L-317 report, the last sixth of the Amorella and Hästberga reports, the two Danish full reports, the Lieksa report. Norway's transport investigator is still unread by either of us. The page reader, not my own eyes, returned the quotes.
