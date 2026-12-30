# WO-CLAIMROWS2: which of these rows says more than its source, or was never really tested?

```text
order      an outside check of 55 claim rows, 9 parts, before any of them goes into a repository
question   row by row: does the source say this? Does the check really test it? What condition would break it?
why        a row in a claim table is read as checked. One that rests on the wrong page, or on a check that could not fail, would be
           built on by the next reader
for        thermodynamic-accountability-framework, method-layer, biological-access-energy-accounting
status     drafts. None of these rows is in any repository. Don't cite them from here
author     the rows come from returns by Perplexity (GLM 5.3, self-report); Claude (Anthropic family, self-report) checked and
           reworded them. So no GLM model and no Claude takes this
taker      Kimi look
needs      web pages, one part at a time. No clone
page       Claude (Anthropic family, self-report) · WO-CLAIMROWS2 · 2026-12-29 · co-authored, CC0
```

## Parts. One part is a full return; say which you did

```text
P1    6 rows   thermodynamic-accountability-framework: Bend procedure against the process safety rule, 29 CFR 1910.119
P2    6 rows   thermodynamic-accountability-framework: When is a plugged well done? DCEA wellhead case, section 15.9
P3    4 rows   thermodynamic-accountability-framework: Energy return at the wellhead: the 20 and the 10, section 15.16 C
P4    5 rows   thermodynamic-accountability-framework: Bend completion procedure, section 6 against the first reports
P5    4 rows   thermodynamic-accountability-framework: Energy use by income group as a source for kappa (Oswald 2020)
P6    6 rows   thermodynamic-accountability-framework: Groundwater before drilling, LM site, Baraga County
P7    9 rows   thermodynamic-accountability-framework: Hormuz: sulfur to phosphate, proposed layer
P8    8 rows   method-layer: Gap search: Perplexity's two audit passes
P9    7 rows   biological-access-energy-accounting: Energy units register, V-001 to V-003
```

## The three questions, for every row in your part

Answer from the row and its source first. "Our check" stands under each part: open it after you have written your own answers.

1. **Does the source say this?** Open it. SAYS IT, SAYS LESS, SAYS SOMETHING ELSE, NOT THERE, or NOT REACHABLE with what happened. Quote
   the sentence or number you rest on, and where it stands.
2. **Does the check really test it?** Now read our check. Could it have come out the other way if the row were wrong? YES or NO, and what
   check could.
3. **What condition would break it?** One condition, with a number, place or date where there is one. Then compare it with ours: is ours
   one that could ever happen?

A row marked VOID claims that something is not known, or that a statement did not hold. Test that the same way: where is the value, or the
page that has it? Finding it is a break.

The writer's returns were pasted to us and are not on GitHub. Where a row's only source is "the return", question 1 is NOT REACHABLE and
questions 2 and 3 still count.

End each part with one line: rows that can go in as written, rows that need a change, rows that should not go in. Then the row you would
change first.

Tags: OBSERVED is read or run at the source, DERIVED is worked out from it, PROPOSED is an idea or a choice, VOID is no value.

## P1. Bend procedure against the process safety rule, 29 CFR 1910.119

Repository: thermodynamic-accountability-framework

```text
the procedure                  https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/docs/bend_completion_procedure_v0.1.md
the rule                       https://www.ecfr.gov/current/title-29/section-1910.119
directive                      https://www.osha.gov/sites/default/files/enforcement/directives/CPL_02-01-065.pdf
1999 letter                    https://www.osha.gov/laws-regs/standardinterpretations/1999-12-20
2000 letter                    https://www.osha.gov/laws-regs/standardinterpretations/2000-04-11-1
```

| row | claim | tag | source |
|---|---|---|---|
| `psm_change` | The rule lets a 'replacement in kind' skip the change review. Check C6 lets nothing skip it. | OBSERVED | 29 CFR 1910.119(l) and (i)(1) |
| `psm_intervals` | The rule redoes its hazard study at least every 5 years and its audit at least every 3. It gives no number of runs for C9. | OBSERVED | 29 CFR 1910.119(e)(6) and (o) |
| `psm_no_papers` | With no papers left, the rule has the record rebuilt and the equipment shown safe. Inspection and testing records are required too. | OBSERVED | 29 CFR 1910.119(d)(2)(ii), (d)(3)(iii), (j) |
| `psm_directive` | The directive that replaced CPL 2-2.45A is CPL 02-01-065, dated 2024. | OBSERVED | OSHA CPL 02-01-065, reread |
| `psm_stay` | The status of the 2000 enforcement stay for production wells is on record. | OBSERVED | OSHA records, checked here |
| `psm_wells` | Whether rounds on shut-in, plugged or dry wells count as 'servicing' under the rule: no letter says. | VOID | 29 CFR 1910.119(a)(2)(ii); 1999 letter |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `psm_change` | holds | nothing | C6 adopts the exception |
| `psm_intervals` | holds | nothing | rule states a run count |
| `psm_no_papers` | corrected here | The return left out that testing records are required. | rule waives records for old wells |
| `psm_directive` | corrected here | The return said 2020. | document shows another date |
| `psm_stay` | corrected here | The return called it unknown. The status itself has to be written in from the source by the reviewer. | no record found |
| `psm_wells` | VOID | Kept VOID. | none stated |

## P2. When is a plugged well done? DCEA wellhead case, section 15.9

Repository: thermodynamic-accountability-framework

```text
the case page                  https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/docs/DCEA_wellhead_case_v0.1.md
Kang 2016                      https://www.pnas.org/doi/full/10.1073/pnas.1605913113
Townsend-Small 2016            https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1002/2015GL067623
Wisen 2020                     https://www.pnas.org/doi/full/10.1073/pnas.1817929116
Oklahoma rules                 https://oklahoma.gov/content/dam/ok/en/occ/documents/ajls/jls-courts/rules/2026/chapter-10-oil-and-gas-conservation-effective-02-18-2026.pdf
```

| row | claim | tag | source |
|---|---|---|---|
| `well_gas_2016` | In Pennsylvania, 88 old wells leaked methane on average 22 g an hour unplugged and 15 plugged. Outside coal areas it was 31 and 0.45. | OBSERVED | Kang et al. 2016, PNAS 113(48):13636 |
| `well_ts_2016` | In four states, 119 plugged wells averaged 0.002 g an hour and 19 unplugged ones 10.02. | OBSERVED | Townsend-Small et al. 2016, GRL 43 |
| `well_age` | 'Century-old wells still flowing' and 'age does not matter': neither is in Kang 2016. | VOID | Kang et al. 2016, reread |
| `well_bc_entry` | Leak paths in abandoned British Columbia wells (57.2, 28.6 and 14.3 percent) stand on seven wells. That is 4, 2 and 1. | OBSERVED | Wisen et al. 2020, PNAS 117(2):913 |
| `well_rules_end` | Oklahoma, Texas and New Mexico end the paperwork at the plug, the filed record and the cleanup. None asks for a leak check after plugging. | OBSERVED | OAC 165:10-11-7; 16 TAC 3.14; NMAC 19.15.25, as cited |
| `well_end_year` | A year after which a plugged well can be called done: no study gives one. | VOID | all six studies |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `well_gas_2016` | holds | nothing | repeat survey differs |
| `well_ts_2016` | holds | nothing | repeat survey differs |
| `well_age` | VOID | Out. | none stated |
| `well_bc_entry` | corrected here | The return gave the percentages as if from a large set. Its liquid leakage figure (0.002 percent) is not in the paper and is out. | more abandoned wells tested |
| `well_rules_end` | not checked | The state rules were not reread here. | a state rule with a post plug check |
| `well_end_year` | VOID | Kept VOID. The end has to be set by measurement. | none stated |

## P3. Energy return at the wellhead: the 20 and the 10, section 15.16 C

Repository: thermodynamic-accountability-framework

```text
the case page                  https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/docs/DCEA_wellhead_case_v0.1.md
the script                     https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/in_progress/eroi_real_time_audit.py
Bakken study                   https://www.sciencedirect.com/science/article/pii/S0360544215014917
```

| row | claim | tag | source |
|---|---|---|---|
| `eroi_10` | The 10 for shale oil is an assumption. No single study gives it. The Bakken study gives 29.3. | PROPOSED | Brandt, Yeskoo and Vafi 2015 (abstract) |
| `eroi_hall_2014` | The Hall, Lambert and Balogh 2014 review is in Energy Policy 64. | OBSERVED | journal record, checked here |
| `eroi_example_label` | eroi_real_time_audit.py prints 6.5 and 8.0 under 'PUBLISHED EROI'. The Bakken paper says 29.3, and no paper was found for the 8.0. The same lines stand in three repos. | OBSERVED | script run here |
| `eroi_water` | What hauling, treating and storing the water costs in energy, plus spills, plugging and later monitoring: not in any of the eight studies. | VOID | all eight boundary readings |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `eroi_10` | holds | nothing | a shale study near 10 |
| `eroi_hall_2014` | corrected here | The return said Energies 7(9):5503. | a second paper with that title |
| `eroi_example_label` | holds | Needs a dated correction in all three. | papers found for 6.5 and 8.0 |
| `eroi_water` | VOID | Kept VOID, never zero. | none stated |

## P4. Bend completion procedure, section 6 against the first reports

Repository: thermodynamic-accountability-framework

```text
the procedure                  https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/docs/bend_completion_procedure_v0.1.md
Aliso Canyon                   https://sntr.senate.ca.gov/sites/sntr.senate.ca.gov/files/8_6_19_aliso_canyon_root_cause_analysis_summary.pdf
Challenger                     https://www.nasa.gov/history/rogersrep/v1ch6.htm
door plug                      https://www.ntsb.gov/investigations/AccidentReports/Reports/AIR2504.pdf
Fukushima                      https://www.nirs.org/wp-content/uploads/fukushima/naiic_report.pdf
```

| row | claim | tag | source |
|---|---|---|---|
| `bend_c3` | Aliso Canyon: 63 casing leaks in 124 wells, and none was investigated. The well that blew was on the 1988 list and was never logged. | OBSERVED | Blade 2019, main report summary |
| `bend_c4` | Challenger: seal damage was seen, measured and accepted as a margin. 'Normalization of deviance' is Diane Vaughan's phrase (1996). It is not in the Rogers report. | OBSERVED | Rogers Commission 1986; Vaughan 1996 |
| `bend_k5_door` | The door plug case: the warning light count is four. | OBSERVED | the accident record, checked here |
| `bend_k4` | Fukushima: the inquiry says the accident was man-made and could have been foreseen. The flag on K4's wording is right. | OBSERVED | NAIIC 2012, English translation |
| `bend_k3` | Bhopal: whether the safety systems were off to save money. The report could not be read here. | VOID | UCC report 1985, scan |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `bend_c3` | not checked | Quoted by the return; not reread in full here. | an earlier failure study found |
| `bend_c4` | holds | nothing | phrase found in the report |
| `bend_k5_door` | corrected here | The procedure's figure is three. | log shows three |
| `bend_k4` | holds | nothing | report says unforeseeable |
| `bend_k3` | VOID | Not checked. The return says the report gives no cost reason. | none stated |

## P5. Energy use by income group as a source for kappa (Oswald 2020)

Repository: thermodynamic-accountability-framework

```text
accepted version               https://eprints.whiterose.ac.uk/id/eprint/156055/
```

| row | claim | tag | source |
|---|---|---|---|
| `kappa_scope` | The paper models household energy by spending group for 86 countries in 2011. That is 78 percent of the world's people. | OBSERVED | Oswald, Owen and Steinberger 2020, accepted version |
| `kappa_exponent` | The 0.86 power law: not in the accepted version. | VOID | accepted version read here |
| `kappa_group` | A group's energy per dollar in this paper is worked out through money. By the weakest-link rule, the step where price stands for quantity may pull it below DERIVED. The note must say why it doesn't. | DERIVED | the paper's limitations; DRT rules |
| `kappa_person` | The rate for one person, for another year, or by position in society: no measurement. | VOID | PGL rule 4 covers the per-person case only |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `kappa_scope` | holds | nothing | published version differs |
| `kappa_exponent` | VOID | Needs the published version before it is used. | none stated |
| `kappa_group` | corrected here | The return graded it DERIVED with no reason given for that step. | physical quantities used |
| `kappa_person` | VOID | The return stretched rule 4 to all three. | none stated |

## P6. Groundwater before drilling, LM site, Baraga County

Repository: thermodynamic-accountability-framework

```text
county wells                   https://www.michigan.gov/egle/maps-data/wellogic/water-wells
USGS readings                  https://api.waterdata.usgs.gov/ogcapi/v1/collections/field-measurements
drought                        https://www.drought.gov/states/michigan/county/baraga
```

| row | claim | tag | source |
|---|---|---|---|
| `lm_wells` | The county file holds 1,705 wells, 436 of them in Arvon Township. The twelve nearest match the earlier list. | OBSERVED | EGLE Wellogic extract, 2026-12-29 |
| `lm_usgs_visits` | The Nestoria well was measured on 27 visits after 1992, and Assinins on 15. The service lists each reading three times. | OBSERVED | USGS field measurements, reread |
| `lm_nearest` | The return skipped a USGS well that is closer than some it lists. | OBSERVED | USGS site list, reread |
| `lm_last_reading` | No USGS groundwater level has been taken in the county since 2007-08-02. | OBSERVED | USGS field measurements |
| `lm_drought` | On 2026-12-22, 54.35 percent of the county was in drought, 27.34 percent of it severe. | OBSERVED | US Drought Monitor, as cited |
| `lm_site` | Water level at the LM site itself: no public measurement. | VOID | the return |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `lm_wells` | holds | One well is missing from the return's list. | recount differs |
| `lm_usgs_visits` | corrected here | The return said 81 and 45. | distinct dates exceed 27 |
| `lm_nearest` | corrected here | Add it, with its levels. | the list shown complete |
| `lm_last_reading` | holds | nothing | a later reading found |
| `lm_drought` | not checked | County figure. It says nothing about the site. | map revised |
| `lm_site` | VOID | Kept VOID. It has to be measured before drilling starts. | none stated |

## P7. Hormuz: sulfur to phosphate, proposed layer

Repository: thermodynamic-accountability-framework

```text
parent file, no sulfur in it   https://raw.githubusercontent.com/JinnZ2/thermodynamic-accountability-framework/3ec62fd8d763264b034f7d2f890ed852e246fc79/concerns/hormuz_cascade_audit.py
```

The sulfur layer's code is in no repository. This is what it computes, so you can do it by hand:

```text
sulfur loss      L = max(0.44 * (1 - open share) - 0.21, 0)          measured run: open share 0.5
phosphate loss   1 - min(1 - 0.70 * L, 0.875)                        0.875 = Mosaic, 1.4 / 1.6
applied P        225 Mt rock * 0.127                                 grain = P lost * 0.5 * 0.30 / 3.5 kg P per t
```

| row | claim | tag | source |
|---|---|---|---|
| `sulfur_me_half` | Middle East sulfur exports fell by half from March to August 2026, to 3.5 million tonnes. Canada made up about a fifth of the combined losses. | OBSERVED | NDSU ATM 2026-11, page text |
| `sulfur_mosaic` | Mosaic sold 1.4 million tonnes of phosphate in the third quarter, against 1.6 a year before. It names 'limited affordable sulfur availability'. | OBSERVED | Mosaic Q3 2026 release, SEC |
| `sulfur_russia_ban` | Russia's sulfur export ban ran under No. 350 (to June 30) and No. 785 (to December 31), and No. 1773 takes it to 2027-03-31. Since August a permit lets out up to 300,000 tonnes of one grade. | OBSERVED | alta.ru and ppt.ru texts; SMM for 1773 |
| `sulfur_floor` | In the code, phosphate loss is 12.5 percent even with no sulfur loss at all. With Mosaic's cut switched off, the 'measured' run falls from 12.5 to 0.7 percent, and from 153 to 9 million tonnes of grain. | OBSERVED | code run here |
| `sulfur_subtract` | The code takes 0.21 off the world's supply. The measured 0.21 is a share of the loss. Used that way, world sulfur loss is 17 percent, not 1. | OBSERVED | code run here |
| `sulfur_rock` | The code counts all the phosphorus in 225 million tonnes of mined rock as applied to crops: 28.6 million tonnes. Farms used about 20.6, so it runs 39 percent high. | OBSERVED | USGS MCS 2026: 47.1 Mt P2O5 in fertilizer, 2024 |
| `sulfur_owner_values` | The simulator's 0.35 share, 0.10 substitution and 16 weeks are the owner's stated values. Nobody reread them from the session. | PROPOSED | the owner's request, as quoted |
| `sulfur_yield` | Any effect of the 2026 sulfur loss on harvests: not observed. The 0.50 for phosphorus left in soil is a guess. | VOID | the note; the code |
| `sulfur_branch` | No branch exists. thermodynamic-accountability-framework holds concerns/hormuz_cascade_audit.py and has no sulfur branch on GitHub. | OBSERVED | branch list, 2026-12-30 |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `sulfur_me_half` | holds | The 6.9, 0.9 and 4.3 million behind it are in Exhibit 2, which would not open here. | customs data revised |
| `sulfur_mosaic` | holds | Wording and the 77 and 42 million dollar idle costs match. This is one company's sales. Its production fell more, from 1,677 to 1,289 thousand tonnes. | filing amended |
| `sulfur_russia_ban` | corrected here | The return missed No. 1059 of 2026-08-21, the permit. The government's own pages would not open here. | ban lifted |
| `sulfur_floor` | corrected here | One company's drop, applied to the whole world, makes 94 percent of the result. | loss is zero when sulfur loss is zero |
| `sulfur_subtract` | corrected here | This may also explain part of the gap to the 35 percent drop in loadings that the note calls a scope problem. | source states 0.21 of world trade |
| `sulfur_rock` | corrected here | Use fertilizer P2O5 times 0.436, not rock. | fertilizer use equals rock P |
| `sulfur_owner_values` | not checked | Against them: about 0.44, and 0.21 of the loss. The 16 weeks is untested. | session reopened shows others |
| `sulfur_yield` | VOID | Kept VOID. The grain and people figures should not be quoted. | none stated |
| `sulfur_branch` | corrected here | The return says it is staged as a proposed branch. It is only in the writer's own copy. | branch appears |

## P8. Gap search: Perplexity's two audit passes

Repository: method-layer

```text
fill conditions                https://raw.githubusercontent.com/JinnZ2/method-layer/22dbc657a91d6484f7fe50b117d7cc1107d35e2d/experimental/gap-organization/fill_conditions.jsonl
12-10 list                     https://raw.githubusercontent.com/JinnZ2/method-layer/fccd668616250f1aa36161177dacaaca9ac53d7e/experimental/gap-organization/search/weekly/2026-12-10/candidates.json
GR-0007 paper                  https://arxiv.org/abs/2611.37612
```

| row | claim | tag | source |
|---|---|---|---|
| `gap_first_pass` | Pass one drafted 31 decision lines: 9 partial, 21 reject and 1 filled. All 31 candidate ids are on the 12-10 list, which holds 369 candidates. | OBSERVED | the first draft; branch gap-search/weekly-2026-12-10 |
| `gap_second_pass` | Pass two drafted 103 lines: 97 reject, 5 partial and 1 filled. The new partials are SUB-05, CAP-02, SCR-04 (two) and SCR-05. | PROPOSED | Perplexity's summary only |
| `gap_gr0007` | GR-0007 stays PARTIAL. The paper's Appendix D asks for the exact version, the access date and the retirement plan. It has no item saying the model stayed the same through the study, and the gap asks for both. | OBSERVED | arXiv 2611.37612 Appendix D; fill_conditions.jsonl line 112 |
| `gap_precision` | Of the leading candidates, 6 of 103 were worth more than a reject: OpenAlex 3 of 70, Crossref 2 of 20, arXiv 1 of 6, Europe PMC and HAL 0 of 7. | PROPOSED | Perplexity's summary only |
| `gap_loop` | Three changes to the search: rank single-word OpenAlex matches lower, drop hits on the source paper itself, and carry a language field for Crossref. | PROPOSED | Perplexity's suggestions |
| `gap_claims_mismatch` | The CFA, HVD and RVC gaps can't be filled by this search. Each asks about one paper's own claim, and the search brings other papers from the same field. | DERIVED | Perplexity's summary; the fill conditions |
| `gap_manhole` | C-e46cf077546f, manholes lifting under a road collar (SUB-03): nobody has read it. It needs a person to open it. | VOID | candidate list of 2026-11-30; it is not on the 12-10 or later lists |
| `gap_other_reads` | Pass one's nine partials against pass two: which still stand is not known. Pass two's summary does not name STR-01, SUB-03, THW-03 or GR-0005. | VOID | both summaries |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `gap_first_pass` | corrected here | The return said six partial. Nine lines carry that mark. | an id not on the branch |
| `gap_second_pass` | not checked | The two files did not come. The counts add up, by source and by language. The list it read is found: the second 2026-11-30 run, 362 rows and 55 gaps (103 lines plus 259 left alone). | file counts differ |
| `gap_gr0007` | corrected here | Both passes said FILLED. | a stability item in the checklist |
| `gap_precision` | not checked | Small numbers. The lines were not here to recount. | recount from the file differs |
| `gap_loop` | not checked | Proposed only. | precision unchanged after |
| `gap_claims_mismatch` | holds | nothing | one such gap filled by the search |
| `gap_manhole` | VOID | Flagged for a read by hand. | none stated |
| `gap_other_reads` | VOID | Needs the 103-line file. | none stated |

## P9. Energy units register, V-001 to V-003

Repository: biological-access-energy-accounting

```text
the branch                     https://github.com/JinnZ2/biological-access-energy-accounting/tree/65f788adde55e5155e6987adabe672f7eb4a354f
compared with PR 2             https://github.com/JinnZ2/biological-access-energy-accounting/compare/2676b5f1ab2cb1012ed1a642c7f75d52da52038a...65f788adde55e5155e6987adabe672f7eb4a354f
```

Do your line WO-REVIEWS1228 part bioaccess-2 before this part, if you mean to take both. That one asks about the commit underneath.

| row | claim | tag | source |
|---|---|---|---|
| `reg_v001` | V-001 can close. EIA's own pages say renewables are counted at 3,412 Btu per kWh, starting with the September 2023 monthly review. | OBSERVED | EIA MER Appendix E and 'Changes to the MER', both read here |
| `reg_switch_date` | The date depends on the product: September 2023 for the monthly review, October 2023 for the short-term outlook and the state data. BAEA-003 uses the October one. | OBSERVED | EIA 'Changes' page; October 2023 STEO, read here |
| `reg_v002_eia` | V-002 stays open, and its EIA half should stay open too. EIA's glossary defines a Btu at about 39 F. Nothing says its data uses that one. | OBSERVED | EIA glossary; the branch's own dated note |
| `reg_v002_llnl` | Which Btu LLNL uses: no document says. | VOID | the branch |
| `reg_v003` | The printed NIST guide puts footnote 9 on the quad row and the web page puts 11. That makes the web page the odd one out. | OBSERVED | NIST SP 811 (2008) as quoted by the branch |
| `reg_test` | The changed test still proves its point: a closed item with no evidence fails. It now empties the evidence itself, because V-003 has some. All 7 tests pass and the validator finds 0 problems. | OBSERVED | rerun here at 65f788ad |
| `reg_no_overwrite` | No earlier text was overwritten. Four status fields changed: V-001, V-003, the EIA half of V-002, and the PDF to 'retrieved'. The rest is added notes. | OBSERVED | field-by-field compare with 2676b5f1 |

Our check:

| row | result | what was changed, or is open | what we say would break it |
|---|---|---|---|
| `reg_v001` | holds | nothing | EIA changes the factor |
| `reg_switch_date` | holds | The October outlook says so itself. | a September STEO with the new method |
| `reg_v002_eia` | corrected here | The branch marks the EIA check CLOSED, beside a note saying the question is not established. | EIA states the variant |
| `reg_v002_llnl` | VOID | Kept VOID. | none stated |
| `reg_v003` | not checked | The NIST file would not open to its appendix here. The reviewer should look at B.8 and B.9. | PDF shows 11 |
| `reg_test` | holds | It is not weaker. The empty list is the same case as before. | validator passes a closed item without evidence |
| `reg_no_overwrite` | holds | nothing | an old note missing |

## First line

```text
REVIEW_PASS   every row in the part you took can go in as written
REVIEW_FAIL   at least one row can't. Name it, with what shows it
HOLD          you can't decide. Name what is missing
```

A pass goes to the owner. It files nothing and merges nothing.

## Rules for this return

```text
OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
top lines     Agent / Model / Session / Based-on / Saw first / Input
Operator      the line reads, word for word: Operator: the owner
name          never write the owner's name, neither the one they go by nor their legal first name,
              in a file, a file name, a branch, a commit, a PR or a board line
status        every claim OBSERVED (you opened or ran it), DERIVED (worked out from it) or PROPOSED (not checked).
              VOID with its reason where you have nothing
limits        read-only: no push to any of these repositories, no comment on a PR, no merge
return        a PR adding the file below, or one self-contained file for the owner to relay
```

-> `dispatch/returns/WO-CLAIMROWS2/Kimi.md`
