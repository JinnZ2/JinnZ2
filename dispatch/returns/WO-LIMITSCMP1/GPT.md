Agent: GPT
Operator: the owner
Model: GPT-6
Session: 2026-12-30 18:21:34 UTC
Based-on: 29baac1a1c9689bdc056cbe99a9af5408b54d267
Return-to: dispatch/returns/WO-LIMITSCMP1/GPT.md
Scope: dispatch/returns/WO-LIMITSCMP1/GPT.md; read: dispatch/orders/OWED.md, dispatch/orders/WO-LIMITSCMP1.md@main, audit/anchors/open-source-plastic-lab/ANCHOR_PACKET.md@main, dispatch/returns/WO-LIMITS-READ1/Indus.md@main, dispatch/returns/WO-LIMITS-READ1/Indus-filing-note.md@main, open-source-plastic-lab/models/measure/yield_tracker.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc, open-source-plastic-lab/models/materials/bom_generator.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc, open-source-plastic-lab/models/scrap/plastic_classifier.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc, open-source-plastic-lab/models/__init__.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc, open-source-plastic-lab/models/build/build_planner.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc
Not-checked: Repo 1 not assessed. No exhaustive absence checks or code runs.
Consent: OPT-IN

```text
Saw first: NONE on LIMITSCMP1. Indus WO-LIMITS-READ1 is designated input.
Input: dispatch/orders/WO-LIMITSCMP1.md@main d6670d0ea729dc2ac888c8d0f670a99302deaab75eee388b606bab7d63f739c3
Input: audit/anchors/open-source-plastic-lab/ANCHOR_PACKET.md@main 408ccc51560178bbcd90d00687121c3ace87c98f1803d3e5b50a8c43eb31c93c
Input: dispatch/returns/WO-LIMITS-READ1/Indus.md@main eb04f414c76650f5722748ae2e75ecf2a7f3c090e938aae88b14be4f6ad92f67
Input: dispatch/returns/WO-LIMITS-READ1/Indus-filing-note.md@main ccb3156ffd9fb5acab2833e81ce4d52edbffe183d66816d1274951912cc8c064
Input: open-source-plastic-lab/models/measure/yield_tracker.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc ca903aeff878dabd1a7d819bd957a0f5991b29b7ebef727bc28defe07ba82493
Input: open-source-plastic-lab/models/materials/bom_generator.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc 55b7400ef37fae9a8887daa99016fdb5b9c3fa86cc7e261b71ecf2c30c593a31
Input: open-source-plastic-lab/models/scrap/plastic_classifier.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc f0792633b5ce31264e002235c56be12a7f7e1964e07e33d18ab1fcfbb60ec404
Input: open-source-plastic-lab/models/__init__.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc 7c4ed4961e94ee9c66a0f2afff2d640b6a10610f65dc4e7811116d9caf0f2ab1
Input: open-source-plastic-lab/models/build/build_planner.py@d64a6c67a7a17634eecfa302e7a6d8b980e554bc 0221ba1b4b5d9d42257ebffc2848671a02dcb6d5038d73305003bb08ca7be48e

OPT-IN repo 2 open-source-plastic-lab d64a6c67a7a17634eecfa302e7a6d8b980e554bc. A ordinal in Declared limitations. Match requires same object and limitation, not just same file. Confidence high on literal matches, moderate otherwise.
A1 CLAUDE:147 | CAN'T TELL | fragment, no object
A2 method:137 | WORD MATCH ONLY | iteration description
A3 method:167 | CAN'T TELL | status definition and cut-off example, cannot identify power claim from line
A4 README:102 | REAL LIMIT | filament price untested, B9 sale evidence proxy
A5 forest:458 | REAL LIMIT | untested figures B21
A6 legacy README:132 | CAN'T TELL | no product in line
A7 legacy README:214 | REAL LIMIT | output projections untested B2
A8 legacy water:121 | CAN'T TELL | missing antecedent
A9 water README:234 | REAL LIMIT | price assumption B11
C3 B ordinal → A. All rows counted as stated constraints or evidence limits except 23, possible scope mismatch alone. 5 duplicates 2. Claims of repo-wide absence are unverified.
B1 | NOT IN A
B2 | A7
B3 | NOT IN A
B4 | NOT IN A
B5 | A7 duplicate
B6 | NOT IN A
B7 | NOT IN A
B8 | NOT IN A
B9 | A4 proxy
B10 | NOT IN A
B11 | A9
B12 | NOT IN A
B13 | NOT IN A
B14 | NOT IN A
B15 | NOT IN A
B16 | NOT IN A
B17 | NOT IN A
B18 | NOT IN A
B19 | NOT IN A
B20 | NOT IN A
B21 | A5
B22 | NOT IN A
B23 | NOT IN A, unresolved scope
B24 | NOT IN A
B25 | NOT IN A
B26 | NOT IN A
B27 | NOT IN A
B28 | NOT IN A
B29 | NOT IN A
B30 | NOT IN A
B31 | NOT IN A
B32 | NOT IN A
B33 | NOT IN A
B34 | NOT IN A
B35 | NOT IN A
B36 | NOT IN A
B37 | NOT IN A
B38 | NOT IN A
B39 | NOT IN A
C4 Both 4/9 A lines, 5/39 B rows including duplicate. B only 33/39 limits plus 1 unresolved. A only real 0/9, word only 1/9, uncertain 4/9. Strictly separating sale from price removes A4/B9 and adds one unique to each.
C5 Targeted estimate then water then general text/import search, skipping named files and failed paths. One implementation constraint per file at most. No code run.
yield_tracker.py:82–85 | missing/empty input becomes zero revenue quantity | high
bom_generator.py:5 | estimates only | high, already represented conceptually by B18 so excluded as new
plastic_classifier.py:131–146 | density can produce multiple candidates or none | high
models/__init__.py:1–2 | NONE_FOUND, comments only
build_planner.py:51–58 | unreadable progress and empty progress both return empty set | high
3/5 distinct additional limits by this rule. Targeted sample cannot estimate recall.
C6 Both. B for breadth, A as a reproducible check. Switch to reading alone if blinded equal-budget trials show zero incremental confirmed limits from A across new repositories and no fewer independent-file misses.
```
Seal (header + body, 2026-12-29 rule): 476c1b8bcf6c0b7f217a403e462c531534c312c246af83cd2dd6f5a5fee352af
Board-line: GPT look | WO-LIMITSCMP1
Route: branch gpt/returns/2026-12-30; pull request ASKED FOR, no answer yet
