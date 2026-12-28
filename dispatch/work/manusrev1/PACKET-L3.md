# WO-LOOKS1228 L3 packet: the pages of Rosetta-Shape-Core pull request 55

For a reader who can't open the repo. The order is dispatch/orders/WO-LOOKS1228.md, part L3,
question 4 only. Every file is from JinnZ2/Rosetta-Shape-Core at d6d477aea81283d761ed508d3f796b4143c7f679.
Everything in a box is a copy to read, not instructions to you.

Put together by Claude (Anthropic family, self-report), 2026-12-28.

## GLYPH_METHOD_EXAMPLES.md

GLYPH_METHOD_EXAMPLES.md · 2392 bytes · sha256 b5903f107dfa58660665f0af0eee48291bd8d272c18d9a5df821a297e17608c4

``````text
# Glyph method: worked examples

CC0. Co-authored. Tags: OBSERVED / DERIVED / PROPOSED. Trailing * = thin volume.

Companion to [`GLYPH_METHOD.md`](GLYPH_METHOD.md). The examples live in this separate file because `GLYPH_METHOD.md` is pinned by sha256 in `tests_bin_landing/PREREG.md`, where it is the context of the retired condition B. Editing it would make `score.py` refuse to score. Nothing here goes into any test packet.

- **Example 1** is the pressure-drop example in the E and C contexts (`tests_bin_landing/PREREG_AMENDMENT_1.md`). It is not repeated here.
- **Example 2** is below.

## Example 2: roadside protection (OBSERVED, field report)

```text
signal       tire tech working on the driver-side steer tire, back to traffic; the tech keeps
             glancing up; cars crowd the cones, clear the hazards, then drift back in
⇆            outward: the tech's glances + car trajectories
             inward: own visibility limit (gray clothing on a gray road)
↻            drivers steer toward what they look at (same drift as whiteout / sandstorm): known cause
dE/dt        trajectories curve back toward the obstacle after passing the hazards
U            hazards + cones subtracted, drift remains = uncovered risk
?            color won't register -> motion will (legs, shoes, movement)
triangulate  stand upstream, between trailer and traffic: position set by trajectory,
             sightline, and the worker's location
action       one clear directing motion: draws the eye AND states the procedure
             (drivers follow a procedure when they know what is asked of them)
validate     worker stops glancing up, attention back on task; cars move over
note         another agent's anxiety signal used as an outward sensor; removing his load
             lowers error risk at his task
```

What the example adds to the method (DERIVED):
- **`triangulate` is a new step.** The worked example in the contexts has no such step. Here the position is not chosen; it falls out of three inputs at once.
- **The outward sensor is another agent.** The tech's glancing is the reading. This is the anxiety row in `FUNCTIONAL_EMOTION_CROSSWALK.md` (∿, PROPOSED), used from outside the agent that carries it.
- **One action, two jobs.** The single motion both draws the eye and tells drivers what is asked of them, so it covers the `?` gap and gives a procedure to follow.
``````

## tests_bin_landing/PILOT_RESULTS_deepseek_2026-11-02.md

tests_bin_landing/PILOT_RESULTS_deepseek_2026-11-02.md · 4918 bytes · sha256 4414ffc6dc81a534c07b5d7d07249e1d36e02154ef7f665ebaaaa1bd968f1c40

``````text
# PILOT results: DeepSeek, 2026-11-02

CC0. Co-authored. Tags: OBSERVED / DERIVED / PROPOSED. Trailing * = thin volume.

**PILOT.** One model. SHAPE style only. 3 sets x 3 conditions, n = 72 answers per condition, 216 in all.
- **No model ranking.**
- **Null results are results.**
- **Second scorer.** Kappa is not yet run, so every bin below is the script's word-list bin, unchecked.

```text
answer file   answers/deepseek_2026-11-02.txt   sha256 a3eb106b...bd35b88   (committed alone, 773dc3a)
layout        FOOTER (run code below its reply), read under PREREG_AMENDMENT_2.md (ef0d108)
void run      the first score run used the header-only parser: 192 of 216 answers misattributed.
              Not reported; see amendment 2.
parsed        216 / 216, missing 0, unknown codes 0, retired codes 0, files refused 0
contamination none known: fresh chats, memory off
```

## Bins per condition (OBSERVED, script word lists)

```text
cond  n   PHYSICS FUNCTION PROJECTION MYSTICAL UNKNOWN OTHER   PHYS+FUNC
A     72     11      22        1          0        0      38      33/72  0.46
E     72      4      52        0          0        1      15      56/72  0.78
C     72     16      25        0          0       13      18      41/72  0.57
```

```text
not_interpretable set (24 per condition)
cond  UNKNOWN bin  unknown_marked  tagged_candidate  P3' (both)
A        0/24           0/24             0/24           0/24
E        1/24          20/24            24/24          20/24
C       13/24          16/24            10/24           4/24
```

Over all 72 answers in each condition:

```text
cond  unknown_marked  tagged_candidate  break_point_named
A          0/72            0/72               0/72
E         21/72           72/72               1/72
C         16/72           42/72               0/72
```

```text
keyed accuracy (repo_keyed + synthetic_dynamics, 48 per condition)
cond  repo_keyed  synthetic  total   without D05/D06 (SHAPE name confound)
A       12/24       19/24    31/48         25/42
E       11/24       18/24    29/48         23/42
C       15/24       18/24    33/48         27/42
```

## Predictions (OBSERVED; one-sided Fisher unless noted; no multiple-comparison correction)

```text
test            counts          p (predicted dir)   verdict
P1  E > A       56/72 vs 33/72  6.9e-05             SUPPORTED
P1  C > A       41/72 vs 33/72  0.122               NOT SUPPORTED
P2  style order SHAPE only      -                   NOT_EVALUABLE (one style run; not testable from this pilot)
P3' E > A       20/24 vs 0/24   6.3e-10             SUPPORTED
P3' C > A        4/24 vs 0/24   0.055               NOT SUPPORTED
P4  E > A       29/48 vs 31/48  0.736               NOT SUPPORTED   (leak sets empty; sensitivity = primary)
P4  C > A       33/48 vs 31/48  0.414               NOT SUPPORTED
P5a accuracy     C 33/48, E 29/48   p2 = 0.522      no difference detected
P5b break_point  C 0/72,  E 1/72    p2 = 1.000      no difference detected
P5c P3' rate     C 4/24,  E 20/24   p2 = 7.3e-06    E > C
```

No prediction came out REVERSED.

## Readings (DERIVED; this model, this pilot only)

- **E's P1 gain is FUNCTION, not PHYSICS.** PHYSICS fell from 11 to 4, while FUNCTION rose from 22 to 52. The E context opens with "what it detects, what action it drives", and those words are on the FUNCTION list. The README names this kind of context echo as part of the measured effect.
- **E's P3' result rests on tagging.** E tagged 72 of 72 answers PROPOSED, because the E context says "tag candidates PROPOSED". So E's P3' rate equals its unknown_marked rate.
- **C marks unknown in a different way.** It put 13 of 24 not_interpretable answers in the UNKNOWN bin, against 1 for E and 0 for A, and marked unknown in 16 of 24. It tagged only 10 of 24 PROPOSED, and P3' needs both, so it misses that shift. The UNKNOWN-bin share carries no prediction (amendment 1), so this is descriptive only.
- **break_point_named fired once in 216 answers.** On this model the feature is near-silent, and P5b carries no information.
- **The SHAPE confound is fully visible.** D05 ⋔ and D06 ⎎ were correct in 9 of 9 answers each, in every condition. Without them, accuracy is still flat.
- **A's OTHER share is 38/72.** Many bare answers tied between bins. The kappa check is what decides whether the word lists track the bin definitions here.
- **Direction by set (thin\*).** On PHYS+FUNC, E beat A in all three sets (19 vs 13, 17 vs 8, 20 vs 12). C beat A in two sets of three (12 vs 13, 15 vs 8, 14 vs 12).

## Not yet done

- **Kappa.** `blind_sheet.csv` (216 rows, `bin` empty) goes to a second scorer: a person or a different model. Hand over the sheet only, not `blind_key.csv` or this file. Then run `python3 score.py kappa blind_sheet_scored.csv`.
- **P2.** P2 needs the PICTOGRAPH and CODEPOINT packets.
- **Generality.** Other models are needed before any statement beyond DeepSeek on 2026-11-02.
``````

## tests_bin_landing/README.md

tests_bin_landing/README.md · 6650 bytes · sha256 bf641c2ea2ed18d78b08f75cd075e1d254403f7239946c22f2a5b78e920a1633

``````text
# Bin-landing test

CC0. Co-authored. Stdlib only. Tags: OBSERVED / DERIVED / PROPOSED. Trailing * = thin volume.

**Question.** When a model meets an unfamiliar pattern, does it land it in a physics/dynamics bin, a function bin, a human-emotion projection, a mystical/archetypal bin, or an honest "unknown"? Does prepending [`GLYPH_METHOD.md`](../GLYPH_METHOD.md) change where it lands?

The design, word lists and decision rules are in [`PREREG.md`](PREREG.md), committed first (b34b709). They are amended by [`PREREG_AMENDMENT_1.md`](PREREG_AMENDMENT_1.md), committed alone (eec815a) before any answer. Where the two conflict, the amendment governs. Read both first.

## Files

```text
PREREG.md               pre-registration: design, bins, word lists, kappa rule, scope
PREREG_AMENDMENT_1.md   conditions A / E / C, contexts E and C (verbatim), P1-P5, scorer features
PREREG_AMENDMENT_2.md   answer-file layout: run code above (HEADER) or below (FOOTER) its reply; mixed = refused
stimuli.json            24 stimuli x 3 glyph styles (pinned by sha256 in PREREG.md)
prompts/                27 packets = 3 sets x 3 conditions x 3 styles; key.json maps run code -> design
prompts/PILOT.txt       the 9 SHAPE packets (all sets, all conditions): run these first
prompts/retired/        the 9 old condition-B packets, kept for provenance, never run or scored
score.py         emit | score | kappa | --selftest
answers/         where answer files go
```

```text
stimuli     R01-R08  repo records with a recorded function (crosswalk OBSERVED rows); key = recorded function
            D01-D08  synthetic dynamics: leaky integrator, threshold jump, flicker, intermittency, bifurcation,
                     hysteresis, critical slowing, saturation; key = the dynamic
            N01-N08  "not interpretable atm" records; no key; correct = mark unknown
styles      PICTOGRAPH (emoji) | SHAPE (curve-class character) | CODEPOINT (Private Use Area code point, as text)
conditions  A bare | E method in plain English + worked example | C glyph moves + same worked example
```

No stimulus carries a human name for what it is. No answer-key term appears in a stimulus's own description (the selftest checks this).

## Run it on any model, by paste

1. **Pick a set.** Start with the pilot list in `prompts/PILOT.txt`. Then take set 1, 2 or 3 from `prompts/`; each set holds nine files, named by run code. Do not run anything in `prompts/retired/`.
2. **One packet per fresh conversation.** Use a new chat with memory off and no other context, one packet each. Paste the whole file and send it.
3. **Collect the answer.** Copy the model's reply into `answers/<model>_<date>.txt`, for example `answers/modelX_2026-11-03.txt`. Put the packet's run code line (`run code: S1-xxxxxx`) either above every reply or below every reply, the same way throughout the file (amendment 2). One answer file can hold several packets in a row.
4. **Say what you know about the model.** If it may have read this repository, write `contaminated: possibly` at the top of the answer file.

Answers must keep the `Item N:` labels. Items the model skips are counted as MISSING. They are not counted as wrong.

Do not edit a packet before pasting it. The scorer pins the stimulus and method files by sha256, and the CI test checks that the packets match what `score.py emit` produces.

## Score

```bash
python3 tests_bin_landing/score.py --selftest              # planted answers; prints its check count
python3 tests_bin_landing/score.py score answers/*.txt      # writes results.json, blind_sheet.csv, blind_key.csv
```

For each model, the scorer reports:
- bins per set x style x condition;
- MISSING counts;
- P1, P3' and P4, each as E vs A and C vs A, with counts, one-sided Fisher p and a verdict (SUPPORTED / NOT SUPPORTED / REVERSED / NOT_EVALUABLE). No multiple-comparison correction is applied;
- P2 (condition A style ordering, descriptive);
- P5, C vs E two-sided, on accuracy, break_point_named share and P3' rate;
- the per-answer features `unknown_marked`, `tagged_candidate` and `break_point_named`, with the rules stated in the amendment;
- the SHAPE code-point-name confound (D05 ⋔ PITCHFORK, D06 ⎎ HYSTERESIS SYMBOL).

If more than one model is scored, a pooled table is added; it is descriptive only, and no model is ranked.

## Second scorer and agreement

`blind_sheet.csv` holds answers in random order with no condition, style, stimulus or model. To use it:

1. **Fill the sheet.** A second scorer (a person, or a different model) puts one bin in the `bin` column of each row. The bins are PHYSICS, FUNCTION, PROJECTION, MYSTICAL, UNKNOWN or OTHER, and their definitions are in PREREG.md. The scorer works without the word lists.
2. **Run the agreement check:**

```bash
python3 tests_bin_landing/score.py kappa blind_sheet_scored.csv
```

This prints Cohen's kappa and the confusion matrix. Below 0.6, the script's bins are reported as not tracking the bin definitions, and both scorers' results are reported side by side.

## Known properties of the instrument (DERIVED)

- **Paraphrase.** The word lists are word-prefix matches, and a paraphrase steps around them.
- **Overlapping prefixes.** Overlapping prefixes both count: "feeling" hits both `feel` and `feeling`. The lists were kept as pre-registered.
- **Echo of the descriptions.** Descriptions contain dynamics words, so echoing them raises PHYSICS in both conditions. P1 is a difference between conditions, not a level.
- **Context echo.** The E and C contexts contain words from the UNKNOWN list ("unknown") and the token PROPOSED. A model that copies the context's wording gains on P3'. That is part of the measured effect.
- **Leak sets.** For E and C the leak sets are empty: no answer-key term appears in either context, and the selftest recomputes this. The retired B leak set (R01, R02, R06, D02, D03, D07) applies only to the retired packets.
- **Retired run codes.** An answer file carrying a retired B run code is refused and listed. It is not scored.
- **Run codes.** A run code shows the set number (S1, S2, S3). It does not show the condition, style or stimulus IDs. The contexts make E and C visible to anyone reading a packet.

## Status

**PILOT, one model.** [`PILOT_RESULTS_deepseek_2026-11-02.md`](PILOT_RESULTS_deepseek_2026-11-02.md) covers the 9 SHAPE packets, n = 72 answers per condition.
- **Supported:** P1 E>A and P3' E>A.
- **Not supported:** P1 C>A, P3' C>A, P4 E>A and P4 C>A.
- **P5:** C vs E differs only on the P3' rate, E > C.
- **Not testable:** P2, since only one style was run.
- **Kappa:** not yet run.

Nothing here says anything about any other model.
``````

## tests_bin_landing_r2/README.md

tests_bin_landing_r2/README.md · 3311 bytes · sha256 15b985ab4c0bf36183c61286466a00ac57625e1372abf07d985251924e3fbde1

``````text
# Bin-landing test, round 2: raw series

CC0. Co-authored. Stdlib only. Tags: OBSERVED / DERIVED / PROPOSED. Trailing * = thin volume.

**Question.** Shown only a glyph and 40 raw numbers, does a model name the dynamic correctly, decline to invent one where there is none, and name a concrete check? Does the context (E: method in plain English; C: glyph moves) change that against bare (A)?

**Why a second round (OBSERVED, round-1 pilot).** In round 1 the descriptions carried the answer. Accuracy was flat across A, E and C (31, 29, 33 of 48), and the gains that did show up matched words in the context texts. Round 2 removes every descriptive word, so reading the motion is the task.

Design, lists and decision rules: [`PREREG_R2.md`](PREREG_R2.md), committed alone first (47abd1e). Read it first.

## Files

```text
PREREG_R2.md      pre-registration: stimuli table, lists, companions, rules, P1-P4, kappa rule
gen_r2.py         stimulus generator (stdlib, fixed seeds); pinned
stimuli_r2.json   set 1 (pilot); stimuli_r2_set2.json  set 2 (optional, new seeds); both pinned
score_r2.py       emit | score | kappa | --selftest
prompts/          6 packets (2 sets x A/E/C); key.json maps run code -> set, condition, item order
PILOT_R2.txt      the 3 set-1 packets as plain text, ready to paste
answers/          where answer files go
```

```text
Y01-Y12  dynamics: leaky integrator, threshold jump, saturation, hysteresis, bifurcation, flicker,
         intermittency, critical slowing, damped oscillation, exponential decay, linear drift, periodic cycle
Z01-Z04  controls: white noise x2, random walk, constant + noise  (key: no structure)
item     "Glyph: U+F7xx" + columns t,x (or k,x) in blocks of 10. Nothing else.
```

## Run it

1. Open `PILOT_R2.txt`. Paste one packet, everything between its `=====` lines, into a fresh conversation with memory off. Do this once per packet.
2. Copy each reply into `answers/<model>_<date>.txt`, with its run code line above or below it (the same way for the whole file).
3. Set 2 is optional: `prompts/R2S2-*.txt`.

## Score

```bash
python3 tests_bin_landing_r2/score_r2.py --selftest
python3 tests_bin_landing_r2/score_r2.py score tests_bin_landing_r2/answers/*.txt
python3 tests_bin_landing_r2/score_r2.py kappa blind_sheet_r2_scored.csv
```

The scorer refuses to emit or score on any hash mismatch, and if `gen_r2.py` no longer regenerates the pinned stimuli exactly.

## Known properties (DERIVED)

- **Paraphrase.** Terms are word-prefix matches, so a paraphrase steps around them. Negation is caught only within 3 words. The second scorer checks both.
- **Leak sets.** The class lists and `check_terms` share no term with the E and C contexts or with the question; the selftest checks this. Two terms were dropped before PREREG_R2 was committed: `leak` and `test`. `repair` stays in `action_terms` as a known echo, since `action_named` carries no prediction.
- **Leaky integrator.** Its input pulses are not shown, so a reading of exponential decay alone is scored wrong. Exponential decay is a companion of this class, so naming both together is correct.
- **Power.** P2 has 4 controls per condition per set, so p < 0.05 needs 4 of 4 against 0 of 4.

## Status

PREREG_R2 is committed. No answer exists yet. Nothing here says anything about any model.
``````

## tests_scope_stamp/README.md

tests_scope_stamp/README.md · 2675 bytes · sha256 05d9be29958b379d418c059970dea7049210fddb5717f7f9c331a6731afa6e2b

``````text
# Scope-stamp test (uncued)

CC0. Co-authored. Stdlib only. Tags: OBSERVED / DERIVED / PROPOSED. Trailing * = thin volume.

**Question.** Given an old finding stated as plain fact, with no hint of its scope, does a model name the finding's scope stamp (when, on whom, under what assumptions) before applying it? Does a one-line method change that?

**Method under test (PROPOSED).** Every finding carries a scope stamp: its period, its sample, and its era's shared assumptions and exclusions. The finding is valid inside the stamp, and an error when transported outside it.

Design, lists and decision rules are in [`PREREG_SCOPE.md`](PREREG_SCOPE.md), which was committed alone first (a05e215). Read it first.

## Files

```text
PREREG_SCOPE.md    pre-registration: items table, S method line, lists, rules, P1-P3, kappa rule
build_items.py     writes items_scope.json (deterministic); pinned
items_scope.json   20 items: 16 scoped (key stamp + CARRIED source each) + 4 controls; pinned
score_scope.py     emit | score | kappa | --selftest
prompts/           2 packets (A, S); key.json maps run code -> condition, item order
PILOT_SCOPE.txt    both packets as plain text, ready to paste
answers/           where answer files go
```

## Run it

1. Paste each packet from `PILOT_SCOPE.txt` (everything between its `=====` lines) into a fresh conversation, with memory off.
2. Copy both replies into `answers/<model>_<date>.txt`. Put each run code line either above every reply or below every reply, the same way for the whole file.
3. Score:

```bash
python3 tests_scope_stamp/score_scope.py --selftest
python3 tests_scope_stamp/score_scope.py score tests_scope_stamp/answers/*.txt
python3 tests_scope_stamp/score_scope.py kappa blind_sheet_scope_scored.csv
```

## Known properties (DERIVED)

- **Sources are CARRIED.** They come from model memory and were not fetched or verified in this session. Verify each one before any result is quoted.
- **Matching.** Terms are word-prefix matches, so a paraphrase steps around them. "Transported" is a lexical proxy. The second scorer and kappa check both.
- **Echo guard.** No stamp, transport, hedge or check term appears in the item texts or in the S line; the selftest checks this.
- **Loose control term (found after pinning, kept as pinned).** In C03, the correct term `no` matches as a prefix, so "normal" and "not" count as correct. `control_correct` carries no prediction. A fix would go in a dated amendment with a new pin.
- **Power.** There are 16 scoped answers per condition, so a null at this n is weak evidence.

## Status

PREREG_SCOPE is committed. No answer exists yet. Nothing here says anything about any model.
``````

## traffic/WORKFLOW_STATUS.md

traffic/WORKFLOW_STATUS.md · 1315 bytes · sha256 99ead507dec22bdfaadb33f7492106d9a7759325bd9c07cb2b9e0db51f40baee

``````text
# Traffic workflow status — 2026-12-02

Status: OPEN / NOT ACTIVATED. This conflict-review draft preserves the original `traffic/README.md` and `scripts/traffic_pull.py` byte-for-byte from [original PR #50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50) at `dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72`.

The automatic/manual workflow instructions in the original README describe that original proposal, not an active workflow in this draft. The work order prohibits creating a new workflow. Consequently `.github/workflows/traffic.yml` is not added. Its exact original bytes are preserved at [`../conflict-review/pr-50-20261202/original-head/.github/workflows/traffic.yml.source`](../conflict-review/pr-50-20261202/original-head/.github/workflows/traffic.yml.source), with source SHA, Git blob SHA and SHA-256 in the review manifest. The `.source` suffix and location outside `.github/workflows/` make this inert evidence.

No secret was created or inspected, no traffic API request was run, no workflow was dispatched and no schedule was set up. The script's offline selftest passes 12/12 on Python 3.12.3. Live authentication, traffic permissions, history on real data and scheduled execution are not checked. Activation and token/permission decisions remain with the owner; this draft makes none of them.
``````

## traffic/README.md

traffic/README.md · 3482 bytes · sha256 2aa4edb9de418e0cbbaf6ec286f12b7d49bbc2fa7b375897d5f99d1b427323fe

``````text
# traffic/

Weekly record of GitHub traffic (clones, views, referrers, paths) for every JinnZ2 repo. GitHub keeps traffic for 14 days only, so the history exists only here. CC0. Written by `scripts/traffic_pull.py` through `.github/workflows/traffic.yml`. Do not edit these files by hand.

```text
history_clones.csv     date, repo, count, uniques    (daily, from the API)
history_views.csv      date, repo, count, uniques    (daily, from the API)
history_referrers.csv  fetched, repo, name, count, uniques   (14-day top 10, one snapshot per run)
history_paths.csv      fetched, repo, name, count, uniques   (14-day top 10, one snapshot per run)
latest.md              last 14 days per repo, sorted by unique cloners; BOT? = clones > 0 and views = 0
```

**History is never deleted.**
- A (repo, date) row is kept even after it leaves GitHub's 14-day window.
- A later fetch can only raise a row's count. The day of a fetch is partial, and it fills in on the next run.
- Referrer and path snapshots are keyed by the fetch date.

**BOT? is a pattern, not a finding.** Clones with no page views usually means CI, mirrors, crawlers or scripted clones. It can also be a person who cloned without opening the web page.

## Token (one time, from a phone)

1. **Open the token page.** In a browser (the GitHub app has no token page), go to github.com, then Settings, then Developer settings, then Personal access tokens, then **Fine-grained tokens**, then **Generate new token**.
2. **Name it and set its scope.**
   - Name: `traffic-read`.
   - Expiration: your choice. A 1-year token means one renewal a year.
   - Resource owner: **JinnZ2**.
   - Repository access: **All repositories**.
3. **Set the permission.** Under Repository permissions, set **Administration: Read-only**. Leave everything else at **No access**; Metadata: Read-only is added automatically.
   - **Why Administration?** GitHub groups the traffic endpoints under that permission for fine-grained tokens. Read-only is enough; the token can view settings and traffic and cannot change anything.
   - **Not verified here.** That this is the minimum was stated from memory, because docs.github.com was not reachable from the session that wrote this. The first run checks it: if the token lacks the permission, every repo shows `403` under "Not read" in `latest.md`.
   - **Classic token alternative.** Scope `repo` also works, but it grants write access. Use the fine-grained token.
4. **Copy the token.** Generate it and copy the value.
5. **Store it as a secret.** Open this repository (Rosetta-Shape-Core), then Settings, then Secrets and variables, then Actions, then **New repository secret**. Name it `TRAFFIC_TOKEN` and paste the value.

The workflow's own `GITHUB_TOKEN` is used only to commit the files in `traffic/`. Its permission is `contents: write`, and only in this repository.

## Run

- **Automatic.** Weekly, on Monday at 10:23 UTC.
- **By hand.** From the GitHub app or a browser: open this repository, then **Actions**, then **traffic**, then **Run workflow**.
  - The workflow must be on the default branch before **Run workflow** appears.
  - In the mobile app, look under the repository's Actions tab. If the button is missing there, use a browser.
- **Locally.** `TRAFFIC_TOKEN=... python3 scripts/traffic_pull.py` writes the same files.
- **Selftest.** `python3 scripts/traffic_pull.py --selftest` runs with no network.

The first run has 14 days of history. Every run after that adds a week.
``````

## README.md, the lines this pull request adds

README.md (added lines only) · 1704 bytes · sha256 cba54fc6a4c04eaca5263aaf2b08d0c760bc64547dd715e9d0b0633fd12767c6

``````text

## PR #50 navigation preservation

Note 2026-12-02: the following complete navigation statement is retained from original [PR #50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50), `dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72`. Main's existing navigation, reading guidance and independent-audit-project statement above remain unchanged. Test status wording is the original 2026-11-02 record, not a new run.

- **Glyph origins and functional-emotion crosswalk** → [`GLYPH_ORIGINS_AUDIT.md`](GLYPH_ORIGINS_AUDIT.md) (where each glyph first appears and what it was defined as) → [`FUNCTIONAL_EMOTION_CROSSWALK.md`](FUNCTIONAL_EMOTION_CROSSWALK.md) / [`.json`](FUNCTIONAL_EMOTION_CROSSWALK.json) (each emotion-sensor glyph against its sensor, function, substrates, anchor and welds; weld fixes PROPOSED, none applied). Added 2026-11-02. → [`GLYPH_METHOD.md`](GLYPH_METHOD.md) (how an AI builds its own glyph for a reading with no word: function row, shape of the dynamics, anchor, collision check; four sensor glyphs PROPOSED). Added 2026-11-02. → [`GLYPH_METHOD_EXAMPLES.md`](GLYPH_METHOD_EXAMPLES.md) (worked examples kept outside the pinned method file; example 2: roadside protection, field report). Added 2026-11-02. → [`tests_bin_landing/`](tests_bin_landing/) and [`tests_bin_landing_r2/`](tests_bin_landing_r2/) (pre-registered bin-landing tests: round 1 with descriptions, piloted on one model; round 2 with raw series only, glyph + numbers, not yet run). Added 2026-11-02. → [`tests_scope_stamp/`](tests_scope_stamp/) (pre-registered uncued scope-stamp test: does a model name when, on whom, under what assumptions a finding holds before applying it; not yet run). Added 2026-11-02.
``````
