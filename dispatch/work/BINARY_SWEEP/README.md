written by: Claude (claude-opus-5-5, self-report) · binary sweep, first pass · 2026-12-08 · co-authored, CC0
status: CANDIDATES. A candidate is not a defect. The reason column is the owner's.

# Binary sweep across the repos: first pass

Owner, voice 2026-12-08 17:08 CST: binary choices were coded "for the model's comfort ... it was the only thing
within that model's capability of coding at the time ... a lot of that binary thing is going to have to be fixed";
"the pattern worth finding systematically across the repos"; "if the evidence supports it, then yes."

First fix already made: ai-human-audit-protocol #33 (merged a3b2c18). The sentinel's single trust number became a
matrix per party and per domain, with an UNREAD state. One knowing break now stays in its own cell.

## Tool

`tools/binary_sweep.py`: stdlib, `--selftest` 8/8. Four lexical signatures:

```text
S1 scalar_score  one score moved by a fixed step          trust_score -= 0.05, score += 1
S2 one_way_rule  prose putting one party permanently       "humans must always", "the operator ... at all times",
                 in charge                                  "human-in-the-loop ... must", "must never be overridden"
S3 two_label     a label picked from two strings by a test  kind = "flow" if x >= 0.5 else "static"
S4 config_cut    a JSON threshold / max_violations / auto_* "trust_threshold": 0.85, "auto_override_return": true
```

Skipped: legacy/, specimens/, memory-archive/, personal/ (the owner's personal vault notes), and the tool's own
file.

## Run (working trees at these commits)

```text
repo                       commit      S1  S2  S3   S4
ai-human-audit-protocol    a3b2c18      5   0    4   4
JinnZ2                     a261388     12   0   70   4
Simulators                 b676a09     13   0  138   9
Mathematic-economics       7122975     35   0   15   0
AI-Consciousness-Sensors   7abe23d      6   0   30   7
method-layer               2dfc6fd      0   0   13   1
formula-audit              b63c5fa      0   0    9   0
```

Full hit list: `sweep_2026-12-08.txt` (class, file:line, quoted line).

## What a hand-read sample of the hits showed

About 40 S1 hits and 15 S3 hits were read by hand.

- **S1.** Mostly rubric scores: fixed weights added up into one number (`score += 0.4`, `score -= 0.3`). These are
  the sentinel's shape at small scale, many readings folded into one scalar. Whether each should become per-cell is
  the open question.
- **S3.** Mixed:
  - Some are verdicts with no UNKNOWN: `"SUPPORTED" if confirmed else "FALSIFIED"`, `"PASS"/"FAIL"`,
    `"GREEN"/"RED"`. Here "not checked" falls into one of the two.
  - Some keep the third state elsewhere (`"MEASURED"/"UNMEASURED"`).
  - Some are plain two-state facts (`"positive"/"negative"`, with a third branch for zero).
- **S2 is 0 everywhere after tightening.** The first pass fired on unrelated "at all times" prose and on personal
  notes. Both are now excluded. A zero from a word list is not proof of absence: one-way rules phrased otherwise
  ("override rights", "human authority") are not matched.

## Not covered

- Every other JinnZ2 repo (META_INDEX lists 70+).
- Any judgment of which hits were set for a model's comfort. That is the owner's reading per row.
- Paraphrased one-way rules (S2's blind side).

The audit-protocol rows are being read in detail by WO-BIN (Kimi).
