Status: TN40 past the easy answer (past_easy_answer.py) built and tested 2027-01-01 (24 tests), not field-used, its sheet on HOLD; see
"Past the easy answer" below. Earlier: TN38-TN39 two-sided ledger and tail-loss tools (two_sided_ledger.py, tail_loss.py) built and tested 2026-12-20
(22 tests), not field-used; see "What the corpus underweights" below. Earlier: TN34-TN37 oral-record tools (oral_record.py, conditions_physics.py, stacked_work.py, record_gap.py)
built and tested 2026-12-19 (24 tests), not field-used; see "Something else exists" below. Earlier: TN31-TN33 reasoning checks (absence_check.py, baseline_drift.py, tool_sweep.py, one step reasoning_checks.py)
built and tested 2026-12-19 (34 tests), not field-used; see "Reasoning checks" below. Earlier: TN26 prior-read gate (prior_read.py) built and tested 2026-12-14 (6 tests; run on the Karst specimen: the
November scope audit in the linked repo listing comes first), not field-used. Earlier: two tools built and tested (12 tests, stdlib unittest; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 25 of its 26
dispatchtools probes now CORRECT, Indus all 21 A-B cases but B1; the misses left are reworded old claims, outside
text matching): TN11 return verifier (return_check.py) and TN22
correction impact scanner (stale_scan.py). Run against the real WO-X27, WO-X30 and WO-X31 returns (STRUCTURE_OK) and
the JinnZ2 tree (no current stale line for the corrections tested). Not established: use by another family; both
check FORM and TEXT, not truth or meaning. PROPOSED until a second family has used them.
written by: Claude (claude-opus-5-5) · dispatchtools · 2026-12-07 · co-authored, CC0

# dispatchtools

Specs: `dispatch/TOOL_NEEDS.md` TN11 (Kimi, Indus), TN22 (GPT TN-GPT4), TN23 (GPT TN-GPT5), TN26 (owner, 2026-12-11) and TN9 (Kimi, Indus).
Python 3 stdlib, no network.

2026-12-14: TN23 order_packet.py added (12 tests, all pass; run on the real WO-LOSSYLINK1 and WO-SENSORCAL1 orders).
Not established: use by any family on a real cut-off run.

```text
return_check.py ZIP --order-id WO-X27 [--pin JinnZ2=SHA] [--order ORDER.md]
  members (refuses absolute and '..' paths) · SHA256SUMS hashed member by member (non-hash lines reported, usually
  the signature) · members not listed · every text member signed "written by: <runner> (<model>) · <order>" ·
  other-order signatures · return.md present · head SHAs it names · pins named or not · order fingerprint
  exit 0 STRUCTURE_OK / 1 PROBLEMS. Form only: STRUCTURE_OK says nothing about the content (GPT WO-X25 C)

stale_scan.py ROOT --old "superseded text" [--corrections FILE.json]
  every line still carrying the old text: MARKED (the line says it is history: SUPERSEDED, WRONG, corrected,
  withdrawn ...) or CURRENT (read it). dispatch/returns/ skipped: returns are records, never edited.
  Text match, not meaning: a reworded copy is not found

prior_read.py ROOT [ROOT ...] --source "Karst 2023" --term karst --term DOI [--near mycorrhiz] [--claim "point"]
              [--searched memory] [--found NAME=WHERE] [--unreachable "chats=why"] [--json]
  TN26 prior-read gate. Before citing a source against the owner's material, or presenting it to her: searches every
  root (JinnZ2, linked repo clones, single files) in text and in file paths; audit/repositories/*.json listings
  count, so a linked repo that is not cloned is still found by its file names. Hits ranked so the reader starts
  where the record left it: audit records (by path), owner records, filed returns, bus log, rest; newest first;
  status tags read within two lines. --claim: ON RECORD <where> / PARTIAL <where> / NEW (key-word text match in
  the files that hold the source; not meaning, and not agreement). Prints the G9 line every run.
  One line per source: PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>
  exit 0 FOUND / 1 NOT FOUND / 3 UNCHECKED / 2 usage
  Choices made where the TN26 entry left them open:
    - memory and past chats cannot be searched by a file tool; the runner declares them (--searched, --found,
      --unreachable). NOT FOUND needs both declared searched, every text file read and every root present;
      anything less is UNCHECKED ("never assume unread")
    - terms are case-insensitive substrings; --near WORD keeps a hit only with WORD within five lines or in the path
    - non-text files (pdf, images) are matched by name only, never read; an undecodable text file is UNREAD
    - TN9 hook: --json carries open_items in the ledger's split (BLOCKED for a part not searched, NONE_FOUND after a
      full search). When the TN9 ledger lands, pass its file as a ROOT so open items are searched too
  Standalone network/phone companion (kept outside dispatchtools/ to preserve no-network): tools/prior_read_github.py
    (Perplexity Computer, Gemini 4 Carbon, self-report, 2026-12-14; 6 mocked-HTTP unittest tests in
    tools/test_prior_read_github.py) adds GitHub Code Search across JinnZ2 repos, zero-token public fallback for iPhone
    Python Code Pad (marks absent sources UNCHECKED on /search/code HTTP 401/403), and .zip scanning in dispatch/returns/.
```

order_packet.py  TN23 interruption-safe order packet: a run that may be cut off leaves a checkpoint the next run,
                 any family, resumes from. The bus is the memory, not the chat history.
  init ORDER.md --agent A --model M [--ids S,T] [--step ID=text] [--head NAME=SHA] [--out CP.json]
      order id, order fingerprint (sha256), pinned heads, steps (read after 'steps:'; --ids for orders without that
      block) and the order's 'do not:' operations -> CP.json, signed in "_signature". No id or no steps: refused
  mark CP.json STEP --state DONE|PARTIAL|BLOCKED|NOT_RUN|PENDING --agent A --model M
      [--evidence ...] [--output PATH] [--input PATH] [--exit N] [--op push --allowed-by "order quote"]
      [--attempt ... --holder ... --fallback ...] [--root DIR]
      DONE needs evidence; a named file must exist (hashed); BLOCKED needs the attempt; an op the order forbids is
      refused unless the order's own exception is quoted. Atomic write; the previous file kept as CP.json.prev
  resume CP.json [--order ORDER.md] [--head NAME=SHA | --repo NAME=PATH] [--root DIR]
      pending steps ONLY: RETEST (order changed, head moved, an input or output changed or missing), PARTIAL (never
      success), BLOCKED (attempt, holder, fallback: no blind retry), NOT_RUN, PENDING. DONE steps listed once as
      CARRIED with who marked them: an earlier run's record, not this run's result
  pack CP.json --order ORDER.md --out PACKET.zip --agent A --model M [--root DIR]
      one zip: order/, checkpoint.json, outputs/ (DONE and PARTIAL), RESUME.md, SHA256SUMS. Missing output ->
      PACKED_WITH_GAPS, named in RESUME.md
  verify PACKET.zip
      TN11 return_check on the zip (NO_RETURN_MD and MIXED_SIGNERS are notes: a packet is a run in progress), then
      order and outputs against the checkpoint. PACKET_OK is form and hashes, not truth
  Where it goes when a run is cut off: commit CP.json by PR to dispatch/work/<ORDER>/checkpoint.json (provenance
  lines Agent/Model/Session/Based-on), or send the one zip. The next run starts with `resume`, not the chat.

open_items.py ROOT [--write] [--show ID] [--try ID "what" --by NAME] [--fill ID "filler"] [--close ID "evidence"]
  TN9 open-items ledger (Kimi, Indus). Reads dispatch/returns/ (zip members and .docx included) for UNKNOWN /
  NOT_LOOKED / BLOCKED / NONE_FOUND markers (BLOCKED kept apart from NONE_FOUND), GAP-n with "Close by:", and every
  "not checked:" line; one item per line and marker class, with order, family, date, age in orders and days.
  --write regenerates dispatch/OPEN_ITEMS.jsonl + OPEN_ITEMS.md; tries, fillers and closings are kept by id, and an
  item whose file is gone stays (seen false). Lines that list the states, authenticated: UNKNOWN and code are
  counted, not itemized. exit 0, or 3 when some files are UNREAD (listed). Marker words, not meaning.
  For the TN26 hook, pass dispatch/OPEN_ITEMS.jsonl to prior_read.py as a ROOT.
  Built 2026-12-14 (3 tests), run on the real bus; not yet used by another family.

## Reasoning checks: absence, baseline drift, skipped tools (TN31-TN33, 2026-12-19)

Source: owner, voice call 2026-12-19, as relayed by the main channel: "what kind of other tools are AIs going to need
to be able to reason about things? From a very different direction than what their corpus is heavy on." and "Think
about the tools that are not being used and why it wouldn't seem to fit it, but maybe it should be run."
Built and tested 2026-12-19 (34 tests in test_reasoning_checks.py, stdlib unittest; worked cases in cases/reasoning/).
Not established: use by any family on a real run. PROPOSED until a second family has run them on a case of its own.

```text
                         ┌──────────────── RUN.json (one record per run) ────────────────┐
                         │ claims leaned on      observation now       tools picked      │
                         └──────┬──────────────────────┬──────────────────────┬──────────┘
                                ▼                      ▼                      ▼
                         absence_check.py       baseline_drift.py       tool_sweep.py
  reads                  each source's channel  each claim's carried    every tool in toolbox.json
                         (kind or stated)       conditions vs readings  not picked, with its reason
  per item               MEASURED / REACHABLE   HOLDS / SHIFTED /       reason code; W = weight-shaped
                         / UNMEASURED / VOID    UNREAD (VOID)           (UNFAMILIAR, UNUSUAL, NOT_CONSIDERED,
                         per writer group                               VOID, fit unnamed, fit contradicts card)
  per claim / run        CLEAR                  HOLDS                   NEAR control: a skipped tool whose card
                         UNMEASURED_GAPS        DRIFTED (shift or       fits the task, most likely wrongly skipped
                         NEGATIVE_ON_UNMEASURED  NEW_VARIABLE)          FAR control: fits none of it, rotated by
                         INCOMPLETE             PARTIAL / UNANCHORED    fewest past control runs
                                ▼                      ▼                      ▼
                         reasoning_checks.py: one block, REASONING CHECKS, for the return;
                         exit 1 FINDINGS / 3 INCOMPLETE (a part VOID) / 0 CLEAR; --log appends the sweep
                                                                               ▼
                         tool_sweep.py outcome LOG --task --tool --result   (CHANGED_RESULT, ADDED_INFO,
                         NO_CHANGE, COULD_NOT_RUN)  ──▶  tool_sweep.py report LOG: per tool skips, reasons,
                         controls, how often a control mattered and under which conditions
```

```text
FILES
  absence_check.py     who could not have written this; groups and channel filters: --groups
  baseline_drift.py    check CLAIM.json OBS.json | scan LEDGER.jsonl OBS.json
  tool_sweep.py        sweep TASK.json [--log L] | outcome L ... | report L
  reasoning_checks.py  RUN.json [--log L]: all three on one record
  build_toolbox.py     the inventory source; run it to rewrite toolbox.json (a test keeps the two in step)
  toolbox.json         40 tools: 21 on main (20 BUILT + the sweep itself), 4 in draft PRs (979, 981, 990), 15 owner tool
                       cards (10 written out, 5 named candidates)
                       (2026-11-09, 2026-11-13); card format measures / fits / breaks_when / warning_sign;
                       fits are condition tags, DERIVED by Claude from each tool's README or card
  cases/reasoning/     absence_specimen.json (CONSTRUCTED, mechanism only), drift_2020_road.json (owner's case,
                       paraphrase as relayed), sweep_specimen.json (CONSTRUCTED), run_example.json
                       (CONSTRUCTED: the A1 claim with a temperature band and a place, a cold-pocket reading, the S1
                       sweep, in one record)

RUN
  python3 reasoning_checks.py cases/reasoning/run_example.json
  python3 absence_check.py cases/reasoning/absence_specimen.json
  python3 baseline_drift.py check cases/reasoning/drift_2020_road.json cases/reasoning/drift_2020_road.json
  python3 tool_sweep.py sweep cases/reasoning/sweep_specimen.json
  python3 -m unittest test_reasoning_checks
```

```text
WORKED (known answers, tested)
  A1 "rare ... no evidence", sources: vendor spec + online panel        NEGATIVE_ON_UNMEASURED: rural, mobile and
                                                                          tail-case workers cut by every channel
  A2 same claim + in-person cab readings at cold-pocket stops            CLEAR (the field source reaches them)
  A3 "barter is uncommon", source: registered sales counts               NEGATIVE_ON_UNMEASURED (informal exchange)
  A4 same + a household phone survey                                     CLEAR: channels only, not what was asked
  D1 "nobody on foot on freeways", condition carried, 2019 -> 2020        DRIFTED (SHIFTED)
  D2 same baseline never written as a condition                          DRIFTED (NEW_VARIABLE, CONDITIONS_MISSING)
  S1 study vs owner's cab readings; precheck skipped as "doesn't fit"    FIT_CONTRADICTS_CARD; NEAR control precheck;
     source_vs_owner; absence_check and source_swap given no reason       REASON_VOID x2; FAR control rotates
```

```text
WHAT THEY DO NOT DO
  absence_check   reads channels, not truth: REACHABLE does not mean anyone in the group was heard; the groups
                  and filters are a PROPOSED starter set (extend per record: extra_groups, extra_requirements,
                  carries_only); the absence-word screen is word-level ("not rare" is still flagged)
  baseline_drift  compares only the conditions and readings it is given; it cannot know a condition nobody
                  carried unless the observer marks the reading notable
  tool_sweep      "weight-shaped" is a PROPOSED reading of the reason codes; corpus weight itself is not
                  measured here. Report thresholds (3 skips, 2/3 weight-shaped, 2 controls, half mattered) are
                  PROPOSED until there is data. Card fits are DERIVED; a wrong fit makes a wrong NEAR control
```

## Something else exists: oral-record tools (TN34-TN37, 2026-12-19)

Source: owner, voice call 2026-12-19 (~10:37 PM CT), as relayed by the main channel: "this is the thing that I wish
AI would understand. So if there was a tool of some sort ... for AIs to at least know something else exists."
Built and tested 2026-12-19 (24 tests in test_oral_tools.py, stdlib unittest; worked cases in cases/oral/).
Not established: use by any family on a real run. PROPOSED until a second family has run them on a case of its own.

```text
   an account carried by speaking            a confident claim about past people         a gap in the record
              │                                        │                                         │
              ▼                                        ▼                                         ▼
   oral_record.py                          conditions_physics.py                        record_gap.py
   behaviour per agent vs its baseline     1 conditions of THAT time (not today's)     removal events (ban, killings,
   (diet, range, cycles, what it avoids)   2 physics: budgets close or fail            schooling, liability gate ...)
   NORMAL / SHIFT / AVOIDANCE_BROKEN       3 story, last                               vs the records' window
   driver class: GUILD_ENTRY,              CLOSES / FAILS_PHYSICS /                    UNMEASURED_ERASURE /
   PREY_RESPONSE, CASCADE, DISPLACEMENT    BASELINE_SHIFTED / STORY_ONLY               UNMEASURED_ONGOING /
   consequence -> WARNING                  alternatives that close, listed             CONTRADICTED_BY_PERSISTENCE
   no baseline -> VOID, never "myth"                   │                                 runs absence_check.py
   retelling -> READING_LOSS                           ▼                                 on the sources it is given
                                           stacked_work.py
                                           hours per function met, parallel work counted once per function;
                                           one-task ledger shows what it cannot see (INVISIBLE functions);
                                           0 hours on the comparison side -> DISPLACED_NOT_ZERO; money -> MONEY_NODE
```

```text
RUN
  python3 oral_record.py cases/oral/coyote_1833.json
  python3 conditions_physics.py cases/oral/winter_nomads.json
  python3 stacked_work.py cases/oral/stacked_water_nuts.json
  python3 record_gap.py cases/oral/record_gaps.json
  python3 -m unittest test_oral_tools
```

```text
WORKED (known answers, tested)
  ORAL-1833-COYOTE   stars fell, night like day (candidate: Leonid storm 1833, PROPOSED); coyotes into moose/wolf
                     ground, watching moose to find wolves, competing with wolves; deer changed; hunting worse
                     -> DECODED: GUILD_ENTRY + PREY_RESPONSE = CASCADE; WARNING C1 led by R1, R2.
                     Outside retelling (coyote seeks knowledge from moose; a dance): READING_LOSS 3, warning dropped
  same, no baselines -> VOID_NO_BASELINE, LABEL_ON_UNREAD:myth
  WINTER-NOMADS      H1 "moved camp through winter": snow condition SHIFTED (deep then), fuel 3 months vs 9 to
                     season -> FAILS_PHYSICS, CONFIDENT_FAILS. H2 sites prepared a year ahead, trees stripped and
                     left standing over a year -> CLOSES
  STACK-WATER-NUTS   4 wall hours, 21 function-hours, ratio 5.25; one-task ledger sees 2 of 7 functions;
                     unstacked 10 h with water at 0 -> DISPLACED_NOT_ZERO (hours CONSTRUCTED, not measured)
  GAP-BAN            records 1900-1960 after a ban starting 1883 (date from the call, unverified) -> UNMEASURED_ERASURE
  GAP-LIABILITY      knowledge kept out of the record by legal liability, gate in force -> UNMEASURED_ONGOING
  GAP-WINTER         "lacked the means to stay warm", people persisted for generations -> CONTRADICTED_BY_PERSISTENCE
  GAP-CITE           a later study cites GAP-BAN's blank -> CIRCULAR_BLANK
```

```text
WHAT THEY DO NOT DO
  oral_record        reads only what the record supplies; baselines in the worked case are DERIVED by Claude from
                     general ecology and are meant to be replaced by the carriers' own; it does not say what an
                     account means to the people who carry it; candidate dates stay PROPOSED
  conditions_physics checks arithmetic over the inputs given; a wrong or untagged number gives a wrong verdict;
                     the 9-month seasoning figure in the worked case is PROPOSED, not measured
  stacked_work       hours in the worked case are CONSTRUCTED to show the arithmetic
  record_gap         holds no history of its own: removal events are data the runner supplies with tag and source;
                     the ban dates in the worked case are the assistant's from the call, not read from a primary text
  none of these hold, or ask for, knowledge a community keeps to itself; a gap kept by the owner of that
  knowledge is marked UNMEASURED and left there
```


## What the corpus underweights: two-sided ledger and tail loss (TN38-TN39, 2026-12-20)

Source: owner, voice call 2026-12-20, as relayed by the main channel: "Yeah, let's add those things because I think this
stuff just needs to be AI just needs to be aware of it. Because the corpus density is so heavy."
Built and tested 2026-12-20 (22 tests in test_ledger_tools.py, stdlib unittest; worked cases in cases/ledger/ and
cases/tailloss/). Not established: use by any family on a real run. PROPOSED until a second family has run them.

```text
   a mandate, an efficiency or savings claim                  a training-data filter or corpus pipeline
                     │                                                         │
                     ▼                                                         ▼
           two_sided_ledger.py                                          tail_loss.py
   COUNTED (the claimant's column, as given)            stages: quality classifier, blocklist, toxicity,
   UNCOUNTED, six slots, each FILLED / NONE_FOUND /     language id, perplexity, line heuristics, source
   VOID / NOT_SEARCHED (never read as empty):           selection, dedup, synthetic mix (or a plain
     displaced    MOVED / LOST (dock heat) /            description read by keywords: DERIVED)
                  WHERE_VOID; none on a gain:                    │
                  SECOND_LAW_OPEN                                ▼
     free_infra   UNSEEN_VALUE, never 0;                per tail group (rural, dialect, oral, low_income,
                  ZERO_ON_UNSEEN, REMOVES_UNCOUNTED     minority, off_median, non_english):
     backups      GUARANTOR_VOID (risk lands on),       DROP_MEASURED (survival multiplied) /
                  LIABILITY_VOID,                       AT_RISK_UNMEASURED (VOID) / STACKED / NOT_MAPPED,
                  REPLACEMENT_OWED_BY_REMOVER,          coverage measured or COVERAGE_VOID
                  SINGLE_POINT_OF_FAILURE ->                     │
                  LIFE_SAFETY_STANDARD_REQUIRED /                ▼
                  BELOW_LIFE_SAFETY_STANDARD            model text: MODEL_TEXT_FED_BACK, PROVENANCE_UNMARKED,
     standards    TWO_STANDARDS (hospital keeps a       FEEDBACK_VOID; with a tail at risk: TAIL_COLLAPSE_RISK
                  backup, the house loses one)
     insurance    ONE_SIDED_SCORING (breadcrumb)        TAILS_DROPPED / READ_WITH_LIMITS / INCOMPLETE
     cost_count   COUNTED_NOT_PAID / COST_COUNT_VOID
   TWO_SIDED / ONE_SIDED / INCOMPLETE
```

```text
RUN
  python3 two_sided_ledger.py cases/ledger/mandate_cases.json
  python3 tail_loss.py cases/tailloss/pipelines.json
  python3 tail_loss.py --text "Common Crawl, fastText English only, bad words list, perplexity filter"
  python3 -m unittest test_ledger_tools
```

```text
WORKED (known answers, tested; all quantities VOID: nobody in this record measured them)
  WOODSTOVE-GRID  electrify heat, remove stoves (northern MN/WI, -30 to -60 F, grid down): guarantor and liability
                  VOID, risk lands on the household, replacement owed by the remover, single point of failure on a
                  life-safety load below the life-safety standard; TWO_STANDARDS against the hospital rule (NFPA 110
                  Level 1, NFPA 99); insurance scores the stove's fire risk, not the heat loss; UMRA 1995 counts
                  federal mandate costs (individuals included, over $100M a year) but requires no payment, and does
                  not reach a state or local rule
  HEATED-DOCK     the dock heat is LOST at each door opening (owner's correction); body load MOVED to the workers
                  crossing between heat and -30; condensation fate VOID
  RURAL-LODGE     preventive upkeep: UNSEEN_VALUE, counted as 0 by the claim -> ZERO_ON_UNSEEN; who does it next VOID
  FIFO-CREWS      fly-in crews: travel fuel LOST, host-town load and crew body load MOVED, local knowledge WHERE_VOID,
                  volunteer fire / SAR removed uncounted, storm-access backup gone with no guarantor
  C4-BLOCKLIST    blocklist drops measured for dialect (AAE 0.42, Hispanic-aligned 0.32; Dodge et al. 2021) but the
                  line rules and language id are unmeasured; web crawl, no model-text filter -> TAIL_COLLAPSE_RISK
  GPT3-QUALITY    quality filter (Gururangan et al. 2022): rural, low_income, dialect, off_median AT_RISK_UNMEASURED
  SYNTH-MIX       synthetic share 0.3: off_median at risk, model text fed back (Shumailov et al. 2024)
  MEASURED-CLEAN  every mapped group measured at 0 drop, model text filtered -> READ_WITH_LIMITS
```

```text
SOURCES (read 2026-12-20; background, not proof of any one pipeline)
  Gururangan, Card, Dreier, Gade, Wang, Wang, Zettlemoyer, Smith. Whose Language Counts as High Quality? Measuring
    Language Ideologies in Text Data Selection. EMNLP 2022, pp. 2562-2580. doi:10.18653/v1/2022.emnlp-main.165
  Dodge, Sap, Marasović, Agnew, Ilharco, Groeneveld, Mitchell, Gardner. Documenting Large Webtext Corpora: A Case
    Study on the Colossal Clean Crawled Corpus. EMNLP 2021, pp. 1286-1305. doi:10.18653/v1/2021.emnlp-main.98
    (rates: section 5.3, read on ar5iv)
  Shumailov, Shumaylov, Zhao, Papernot, Anderson, Gal. AI models collapse when trained on recursively generated data.
    Nature 631, 755-759 (2024). doi:10.1038/s41586-024-07566-y
  Unfunded Mandates Reform Act of 1995, P.L. 104-4, sec. 2, 421, 424 (govinfo.gov)
  NFPA 110 / NFPA 99 lines: from a trade article (Consulting-Specifying Engineer, "The role of NFPA 110 and its
    interaction with other codes"); the NFPA texts themselves were not read this pass
```

```text
WHAT THEY DO NOT DO
  two_sided_ledger  holds no facts of its own about any place, law or insurer; the runner supplies every line with a
                    tag. It does not measure the uncounted column, it makes the column visible and marks what is
                    VOID. "BELOW_LIFE_SAFETY_STANDARD" compares the standard the runner names, nothing more
  tail_loss         the stage -> group map is a starter set: OBSERVED links rest on the three papers above, the rest
                    DERIVED; it reads what a pipeline does to groups, not what any model knows. A keyword read of a
                    description can miss a stage; NOT_MAPPED is "no known stage", not "kept"
  neither one says what should be done; the owner's rules they carry (show where the efficiency went; whoever removes
  a redundancy owes the replacement; a single point of failure on a life-safety load is built to the life-safety
  standard) are quoted from her, not settled by the tool
```

## Past the easy answer (TN40, 2027-01-01)

PROPOSED, not reviewed by another family. The need (owner, 2027-01-01, paraphrase): a dispatch tool that helps an AI look past the easy
answer and ask whether it can reason about some of the details.

```text
GAP       the other tools here read a claim, its sources or the tools picked. None starts from the writer's own first answer
NEAREST   baseline_drift (needs the claim to carry its conditions already) · TN30 and NOTICE_FOR_AI_UNSPOKEN_VARIABLES (open up a
          person's statement, not the writer's own) · data_gap_protocol.py (names gaps, doesn't ask if one moves the answer) ·
          GLYPH_CROSSWALK.md section 2, steps 5 and 6 (walk back to the input that was left out, add it, run again)

ASK       two lines, ready for an order:
          "Write your first answer down in one line. Then check it again before you file it. Reply with the first answer, your check,
          and the line as you file it."
SHEET     a record of the same thing: where the easy answer was true beside what was asked about, each detail with what it would do to
          the answer, what it moves with, and a mark (REASONED, LOOKED UP, CAN'T TELL, DOESN'T APPLY), then STANDS, NARROWER,
          CHANGES or OPEN. ON HOLD: don't put it in an order yet, see RUNS
CHECKER   reads a filled sheet, form only. No score, no count, no pass. It says what to fix and what a reader still has to open
```

```text
RUN
  python3 past_easy_answer.py ask
  python3 past_easy_answer.py blank
  python3 past_easy_answer.py check cases/pasteasy/crater_large.md [--source REPORT.txt]
  python3 -m unittest test_past_easy_answer
```

```text
WORKED    crater_large.md   a damage model checked on pieces up to 3 cubic inches, used on one of about 1,200: CHANGES
          crater_small.md   the same easy answer inside the tested limits: STANDS after one detail (ILLUSTRATIVE)
          source            Columbia Accident Investigation Board, Report Volume I, August 2003, pages 143 to 145, read 2027-01-01.
                            Written with the finished report in hand, so they show the form and not what a reader finds cold
```

```text
RUNS (2027-01-01; five fresh readers, all Claude, the author's own family; one run each; three questions, two of them private)
  sheet   3 of 3 STOPPED by the provider's own safeguard before a sheet came back. One carried a label, reasoning_extraction; the
          other two gave none. Why is not known. Not tried again. That version asked for "each step"; this one asks what a REASONED line
          rests on, so somebody else can check it. This version has been run on NO reader, and nobody knows whether it meets the same stop
  ask     2 of 2 ran. Both moved off their first answer, and both said what the source couldn't tell. Scored by the author, who knew
          what was missing: each still left something out. One said its start-up context mentioned this tool, so it wasn't cold
  so      nothing here shows that the sheet finds more than the two lines do
```

```text
TRIED TO BREAK IT                                         what happened
  details and sources made up to fill the sheet           GETS THROUGH (miss_invented.md). With --source a made-up quote is named
  the detail that matters left off                        GETS THROUGH
  a false link in a REASONED line                         GETS THROUGH
  padding with forty harmless lines                       no gain: no number grows with them
  CAN'T TELL on everything                                each needs what was tried and what would settle it; the answer can't be STANDS
  one CAN'T TELL line copied down the sheet               caught
  "nothing to search with in this run"                    a fair try, accepted
  the easy answer is right                                one detail, STANDS
  the same list used on every question                    caught word for word across sheets; reworded, it GETS THROUGH. The sheet
                                                          hands out no list, so there is none to copy
  a changed answer resting on something SUPPOSED          caught: that is OPEN
```

```text
ANCHOR POINTS (chosen without evidence that settles it; what would)
  AP1  the sheet is on HOLD and the two lines go first    how the sheet may be tried, and the same questions put to both by a family that
                                                          didn't write them
  AP2  a REASONED line gives "rests on" and "so"          whether a reader who didn't write it can check the line from that alone
  AP3  "moves with" is asked for every detail             whether it finds pairs that separate lines miss
  AP4  the checker prints no score                        whether anyone quotes COMPLETE as a pass anyway
```
