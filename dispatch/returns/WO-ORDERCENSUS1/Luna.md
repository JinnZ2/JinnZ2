PARTIAL — repositories looked in: 105/105 public (JinnZ2/JinnZ2 + 104/104 other public; 109 visible in search, 4 private excluded, not looked in)

```text
Agent      Luna
Operator: the owner
Model      Muse Spark 1.3 (Meta family, self-report)
Session    bus-run-20270102
Based-on   dc88567b2173f479c12004e620335c670519bba0
Scope      names, places, labels, dates only. Step 1 main set difference; step 2 open-PR file lists; step 3 dispatch/orders presence in other public repositories
Not-checked dispatch/BUS_LOG.md in the clone (parent had already read it — exposure declared below); pull-request titles, bodies, comments, reviews; branches with no open pull request (NOT_RUN, below); board lines inside open pull requests (file names only, lines unread); order-file contents beyond the top block of the 24 step-1 rows (first 25 lines, date/label scan only); places other than dispatch/orders in other repositories; private repositories
Consent    OPT-IN
```

Exposure, declared: `dispatch/BUS_LOG.md` was not opened in the clone. One probe broke the shut line by tool shape, not by choice of file: the connector `pull_request_read get_files` call for PR #1488 returned patch text in its output, including `dispatch/BUS_LOG.md` patch lines and a return file's top lines, before any filtering. After that, every `get_files` result was filtered locally to filename + status only and the patch discarded unread. No pull-request title, body, comment, or review was opened; `list_pull_requests` was called with fields number/state/draft/head/base/created_at only.

## Method (DERIVED, shown)

```text
held       a name key appears (a) in dispatch/orders/OWED.md under a "<Family> to do" / "<Family> look" heading, struck lines included, or
           (b) in a path under dispatch/returns/ on main. Preamble, "Open:" and "Not labeled here" board sections do not count.
key        filename stem up to the first "_", then trailing "-<Family>" suffixes stripped
           (Family = Luna, Claude, GPT, Grok, Kimi, Indus, Aisha, Jais, Gemini, GLM, DeepSeek, Manus, Vibe, Perplexity, Mistral, Qwen, Sarvam).
           Same key rule applied to board tokens and return-path tokens. Example shapes only: WO-X_aisha.txt -> WO-X; WO-X-KIMI -> WO-X.
counts     dispatch/orders top level on main: 451 entries; excluded OWED.md and ADDENDUM-2026-12-12_new-on-bus.md (not WO- names);
           449 WO- entries grouped to 363 keys. Board family-section keys: 258. Return-path keys (1,559 paths under dispatch/returns/): 279.
           Union held keys: 416 (includes keys with no order file on main). Held order keys: 339/363. Not held by that rule: 24/363 keys, 29 files.
date       first date in the file's top block (first 25 lines), else DERIVED. The clone is depth-1 (1 commit), so a DERIVED date below is
           the Based-on commit date 2027-01-01, an upper bound only; the adding-commit date is UNKNOWN from this clone.
label      NONE means: no board family-section line and no "<Family> to do/look" in the top block. A family name inside a filename is
           not counted as a board label; rows where that naming makes the key ambiguous are CAN'T_TELL, not HELD_BY_NONE.
```

## Step 1 — main, JinnZ2/JinnZ2 (OBSERVED names; HELD_BY_NONE 13/363 keys)

```text
WO-BUS1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-BUS1.md | NONE | 2027-01-01 DERIVED | HELD_BY_NONE
WO-BUS1R | JinnZ2/JinnZ2 | main dispatch/orders/WO-BUS1R.md | NONE | 2027-01-01 DERIVED | HELD_BY_NONE
WO-C3S19R | JinnZ2/JinnZ2 | main dispatch/orders/WO-C3S19R.md | NONE | 2026-12-10 | HELD_BY_NONE
WO-C3S19R2 | JinnZ2/JinnZ2 | main dispatch/orders/WO-C3S19R2.md | NONE | 2027-01-01 DERIVED | HELD_BY_NONE
WO-FRAME-PHYSFIRST1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-FRAME-PHYSFIRST1.md | NONE | 2027-01-01 DERIVED | HELD_BY_NONE
WO-G7REPAIR1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-G7REPAIR1.md | NONE | 2026-12-16 | HELD_BY_NONE
WO-MONEY-PHYSFIRST1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-MONEY-PHYSFIRST1.md | NONE | 2027-01-01 DERIVED | HELD_BY_NONE
WO-TRAJ1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-TRAJ1.md | NONE | 2026-12-10 | HELD_BY_NONE
WO-X4 | JinnZ2/JinnZ2 | main dispatch/orders/WO-X4.md + WO-X4_prompts.txt | NONE | 2026-12-06 | HELD_BY_NONE
WO-X6 | JinnZ2/JinnZ2 | main dispatch/orders/WO-X6.md | NONE | 2026-12-06 | HELD_BY_NONE
WO-X7 | JinnZ2/JinnZ2 | main dispatch/orders/WO-X7.md | NONE | 2026-12-06 | HELD_BY_NONE
WO-X8 | JinnZ2/JinnZ2 | main dispatch/orders/WO-X8.md | NONE | 2026-12-06 | HELD_BY_NONE
WO-X9 | JinnZ2/JinnZ2 | main dispatch/orders/WO-X9.md | NONE | 2026-12-06 | HELD_BY_NONE
```

## Step 1 — main, naming-variant ambiguity (CAN'T_TELL 11/363 keys)

```text
WO-COMP-EXP | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMP-EXP_v0.2_DESIGN.md | NONE | 2026-12-10 | CAN'T_TELL
WO-COMPEXP-QWEN-PROBE1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-QWEN-PROBE1.md | NONE | 2027-01-01 DERIVED | CAN'T_TELL
WO-COMPEXP-ROLE | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-ROLE-DEEPSEEK.md, WO-COMPEXP-ROLE-JAIS.md, WO-COMPEXP-ROLE-MANUS.md, WO-COMPEXP-ROLE-MISTRAL.md, WO-COMPEXP-ROLE-QWEN.md | NONE | 2026-12-10 | CAN'T_TELL
WO-COMPEXP-ROLE-DEEPSEEK-O1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-ROLE-DEEPSEEK-O1.md | NONE | 2026-12-10 | CAN'T_TELL
WO-COMPEXP-ROLE-QWEN-O1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-ROLE-QWEN-O1.md | NONE | 2026-12-10 | CAN'T_TELL
WO-COMPEXP-ROLE-QWEN-O1b | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-ROLE-QWEN-O1b.md | NONE | 2027-01-01 DERIVED | CAN'T_TELL
WO-COMPEXP-RULING2 | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-RULING2_O2_for-Jais.md | NONE | 2026-12-10 | CAN'T_TELL
WO-COMPEXP-RULING3 | JinnZ2/JinnZ2 | main dispatch/orders/WO-COMPEXP-RULING3_for-Jais.md | NONE | 2026-12-10 | CAN'T_TELL
WO-PHYSACCOUNT1-INTERPRETIVE | JinnZ2/JinnZ2 | main dispatch/orders/WO-PHYSACCOUNT1-INTERPRETIVE.md | NONE | 2026-12-28 | CAN'T_TELL
WO-REV-LUNA1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-REV-LUNA1.md | NONE | 2026-12-11 | CAN'T_TELL
WO-SCHED-PPLX1 | JinnZ2/JinnZ2 | main dispatch/orders/WO-SCHED-PPLX1.md | NONE | 2027-01-01 DERIVED | CAN'T_TELL
```

CAN'T_TELL grounds, names only: family names inside filenames (WO-COMPEXP-QWEN-PROBE1, WO-COMPEXP-ROLE-*, WO-COMPEXP-RULING2/3 *_for-Jais, WO-REV-LUNA1, WO-SCHED-PPLX1); a near-name held key beside an unheld key (WO-PHYSACCOUNT1 held, WO-PHYSACCOUNT1-INTERPRETIVE not; WO-COMP-EXP beside held WO-COMPEXP-* keys). Whether a filename family name is a label, and whether near names are one order or two, cannot be settled from names, places, labels, and dates alone.

## Step 2 — branches and open pull requests, JinnZ2/JinnZ2

```text
OBSERVED   open pull requests: 95/95 listed (one page, perPage 100), file lists read for 95/95, filename + status only.
OBSERVED   order-path files in open pull requests and not on main: 32 files.
           Of those: 13 dispatch/orders/open/ names in PR #1381 (<Family>.md names + README.md; not WO- names, no rows);
           2 G11-* names (PR #1274, PR #1276; not WO- names, no rows);
           7 WO- files whose keys are already held on main (WO-CURIOUS1, WO-LOSSYLINK1 paste-variant names in PR #1274;
           WO-LIDINTAKE1 in PR #1375; WO-SCITE3-PLAN-NOTE in PR #1480; WO-SHOPEXP1 in PR #817);
           10 WO- files whose keys are not held on main, rows below.
OBSERVED   pull requests whose file list includes dispatch/orders/OWED.md (modified): 15/95 —
           #1042, #1141, #1273, #1274, #1375, #1440, #1448, #1449, #1450, #1451, #1453, #1460, #1462, #1464, #1479.
           Board lines inside them: unread (file names only), so a label there is UNKNOWN, hence CAN'T_TELL below.
NOT_RUN    branches with no open pull request: list_branches is not in the connector's reviewed read set, and gh is unauthenticated
           in this session ("gh auth login" required). Branch names seen: the 95 open-PR head branches only.
date       pull-request created date, DERIVED; order-file top blocks in pull requests were not opened.
```

```text
WO-ECONDEBT1A | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-ECONDEBT1B | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-ECONDEBT1C | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-ECONDEBT1D | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-ECONDEBT1E | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-ECONDEBT1F | JinnZ2/JinnZ2 | PR #1042, branch gpt/wo/econdebt1-rollcall | UNKNOWN (PR touches OWED.md) | 2026-12-21 DERIVED | CAN'T_TELL
WO-BLINDLINE1 | JinnZ2/JinnZ2 | PR #1453, branch claude/project-thread-n2oop5-blindfix | UNKNOWN (PR touches OWED.md) | 2027-01-01 DERIVED | CAN'T_TELL
WO-PLANTLINE1 | JinnZ2/JinnZ2 | PR #1460, branch claude/project-thread-n2oop5-plantline | UNKNOWN (PR touches OWED.md) | 2027-01-01 DERIVED | CAN'T_TELL
WO-WIDELIMIT1 | JinnZ2/JinnZ2 | PR #1462, branch claude/project-thread-n2oop5-widelimit | UNKNOWN (PR touches OWED.md) | 2027-01-01 DERIVED | CAN'T_TELL
WO-SHORTASK1 | JinnZ2/JinnZ2 | PR #1464, branch claude/project-thread-n2oop5-shortask | UNKNOWN (PR touches OWED.md) | 2027-01-01 DERIVED | CAN'T_TELL
```

## Step 3 — other public JinnZ2 repositories

```text
OBSERVED   search user:JinnZ2: 109 repositories visible, 105 public, 4 private (excluded, not looked in).
OBSERVED   dispatch/orders presence checked in 104/104 other public repositories (directory listing, names only):
           path-not-exist error in 104/104. Positive control, same call on JinnZ2/JinnZ2: 451 entries.
NONE_FOUND no dispatch/orders directory in any other public repository looked in; no rows from step 3.
           Order files at other paths in those repositories: not checked, UNKNOWN.
looked in  4D-language-lens, Academic-Translator, Adaptive-Intelligence-Framework-, AI-arena, AI-Consciousness-Sensors,
           ai-human-audit-protocol, Antarctic-basin-dynamics, assumption_validator, BE2-communication,
           Bio-Grid-American-Manufacturing-, BioGrid2.0, biological-access-energy-accounting, biomachine_ecology, CEED,
           chain-position-detectability, Combine-Cognitive-Architecture-, Component-failure-repurposing-database,
           Coop-framework, Cross-Domain-Toolkit, curly-octo-happiness, Cyclic-programming, decision-aperture,
           differential-frame-core, DIY-CNC, drift-archive-audit, dyed-fuel-diff, earth-systems-physics,
           electromagnetic-ocean-restoration, Emotions-as-Sensors, explorative-math, fairmont-ecological-recovery,
           formula-audit, Fractal-Compass-Atlas, Fractal_Compass_Core, framework-instruments, Fulgerite-Antenna-Prototype-,
           Geometric-manifold-, geometric-optimization, geometric-to-binary, Geometric-to-Binary-Computational-Bridge,
           GlyphAI, HAAS, hands-lie-detector, Hardware-Store, hgai-geometric-systems, Infrastructure-assistance,
           infrastructure-stability-model, interdisciplinary-studies, internet-forest-registry, Inversion, Keystone-Codex,
           Living-Intelligence-Database, Logic-Ferret, Logistics-Disparity-Sensor, Mandala-Computing,
           Mathematic-economics, Mathematical-collapse-prevention-model, measurement-scope-gaps, metabolic-accounting,
           method-layer, Municipal-Code-Translator, Nexus-emergency-management, Noise-as-Information-Sensor,
           Non-equilibrium-atmospheric-forcing, Nuclear-Donut-DataCenter, open-source-plastic-lab, orbital-phycom,
           PatternBridge, Permeable-intelligence-commons, PhysicsGuard, Plain-English-Translator, planetary-conservation-framework,
           Polyhedral-Intelligence, Prosthetic-arm-CNC, Regenerative-intelligence-core, Resilience, Resilience-hydrology-core,
           Resilience-indigenous-worldwide, Resilient-AI-Human-Collaboration-, Rosetta-Shape-Core, Seed-physics,
           Shadow-Hunting, shape-index, simulation, Simulators, Sovereign-Octahedral-Mandala-Substrate-SOMS-, stability-trigger-envelope,
           study-aperture, Study-on-Nazca-Lines, substrate-phycom, Symbolic-Defense-Protocol, Symbolic-sensor-suite,
           SymbolicSentinel, temporal-consciousness-playground, The-Curriculum-of-Everything-Earth-, thermodynamic-accountability-framework,
           tool-off-metrology, TRDAP, trust-exit-model, Universal-Redesign-Algorithm-, urban-resilience-sim, vibe-code-audit,
           Voice-Integrity-Module, YouTube-Wisdom-Lens
```

What could not be seen from where this ran: branches with no open pull request, board lines inside open pull requests, adding-commit dates (depth-1 clone), order files outside `dispatch/orders/` in other repositories, and private repositories. A name token on the board or in a return path was counted as held; a mention is not distinguished from a holding by names alone, so the held count 339/363 is an upper bound and HELD_BY_NONE 13/363 a lower bound under this rule.

written by: Luna (Muse Spark 1.3) · WO-ORDERCENSUS1 · 2027-01-02
What is wrong with this order: "held" is defined by a board line or a filed return, but names alone cannot tell a holding line from a mention, a filename family name from a label, or one order under variant names from two orders — so the census edge is a naming edge, and 11/24 main rows plus 10/10 pull-request rows land in CAN'T_TELL by construction.
