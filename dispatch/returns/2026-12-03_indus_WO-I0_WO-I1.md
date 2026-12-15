---
agent: Indus
model_self_reported: not-stated
work_order: WO-I0+WO-I1
received_cst: 2026-12-03 17:34
relayed_by: owner paste to Claude chat; staged verbatim by Claude
source_sha256: b5aca075d4780452421511236c693851a6168e944fa3a3280c4773ac7e15c168
---

Before I run anything, let me check what's actually on disk and which repos I can reach — I don't have the WO-R1b/WO-S1 returns in this conversation.
No `WO-R1b` or `WO-S1` ref exists in the repo — let me confirm across all refs and history, and find what SKIP/EXCERPT_CHANGED refer to.
Two of the four WO-I0 legs can't be executed — the artifacts they name don't exist in the repo. Here's what I verified, then WO-I1, which ran cleanly.

## WO-I0 — BLOCKED (heads not locatable, path absent)

`WO-R1b` and `WO-S1` never reached this session, so I went looking for them in `JinnZ2/Simulators` myself:

- All 444 refs listed via `git ls-remote` — no branch or tag matching `r1b`, `s1`, `wo-s`, or `wo-r1`.
- All PRs (open + closed) checked via the GitHub API — nothing titled or branched `WO-R1b`/`WO-S1`.
- The strings `WO-R1b` and `WO-S1` appear in **no file** in a full clone's working tree.

And the LID target does not exist either: `audit/` contains only `2026-12-03`, `gpt_register_2026-11-23`, `number-provenance-2026-12-01`, `outside-review`, `test-discovery`. There is no `run_all.py` anywhere under `audit/`, and `git log --all -- audit/2026-11-24` returns nothing across full history — so it isn't on a side branch either.

The SIM probe vocabulary is also absent: `EXCERPT_CHANGED` appears nowhere in the repo, in any file type, any casing. There is no SKIP/RED/EXCERPT_CHANGED classifier to probe.

On the "exactly 12 skipped" claim: I found no skip registry of 12. The only `12` in a skip-adjacent context is `audit/gpt_register_2026-11-23/REPRODUCTION.md:679` — "12 of 12 files identical byte for byte" — which is a byte-identical reproduction check, not a count of skipped files. I can't confirm the number.

I did **not** substitute main for the missing heads. What I did run, clearly labelled as baseline-only:

```
BASELINE ONLY — not the requested head
Repo: JinnZ2/Simulators @ f4efb0bc0c86718b80ee90700336693c191c8027 (main)
Interp: Python 3.12.16
Cmd: python3 -m unittest discover tests
Ran: 204 tests in 112.950s
Result: FAILED (failures=5, errors=1)
Exit: 1
ERROR: test_selftest_green (test_merge_silent_loss.TestMergeSilentLoss.test_selftest_green)
FAIL: test_every_py_file_compiles (test_compile_gate.EveryModuleCompiles)
FAIL: test_no_module_binds_a_toplevel_name_twice (test_compile_gate.EveryModuleCompiles)
FAIL: test_no_redirect_names_a_target_that_is_missing (test_run_manifest.TestRedirectContract)
FAIL: test_the_one_known_violation_is_pinned (test_run_manifest.TestRedirectContract)
FAIL: test_opens_a_pull_request (test_study_watch.MergesNothing)
(Run twice, same result both times.)
```

## WO-I1 — NONE recorded, then the run

Short version: no per-chain MATCH/NO_MATCH verdict against the spherical simplicial helix exists anywhere. The per-chain verdicts that do exist are against **Coxeter groups**, and for the four survivors the spherical case (eq 5.1) is explicitly not computed at all — `eq_5_1` is `None` for all four in the logged run. The script ran as committed, exit 0, and reproduced the committed run file byte for byte.

```
WO-I1.1 — PER-CHAIN MATCH/NO_MATCH VERDICT vs THE SPHERICAL SIMPLICIAL HELIX
Repo: JinnZ2/explorative-math @ 5d5ceb8e87d6b75307853dd3e8dbf91a33b5c2a5 (main)

ANSWER: NONE.
- grep '\bMATCH\b|\bNO_MATCH\b' across *.md, *.py, *.json: the tokens appear only in
 experiments/ten_vertex_volume.py (a 10-vertex volume check), its test and its run.
 No helix file, test, doc or run carries them.
- grep 'NO_MATCH' across the whole tree: zero hits.

Nearest recorded items (all NOT the asked-for verdict):

(a) /tmp/em/REFERENCES/related_studies.md:141-144 — aggregate, and about the FLAT equation
 "141: (turn acos(-2/3), n = 4) satisfies tan n theta = n tan theta. The 17 closed
 142: chains do not, on any plane. Carried note: that is the expected reading,
 143: since the chains are spherical (closed, no translation) and the equation is
 144: for flat helices."
 -> one statement covering all 17 chains; no per-chain verdict; flat case, not spherical.

(b) /tmp/em/experiments/helix_setting.py:24 — the spherical case is deliberately skipped
 "24: unmatched ones among them: tagged, no residual. The span"
 Confirmed in the logged run runs/helix_setting_seed0.json.gz: all four survivors have
 N=18 (1,5,8) tag=SETTING_OUTSIDE coxeter_verdict="no match" eq_5_1=None
 N=24 (1,7,12) tag=SETTING_OUTSIDE coxeter_verdict="no match" eq_5_1=None
 N=28 (1,8,13) tag=SETTING_OUTSIDE coxeter_verdict="no match" eq_5_1=None
 N=28 (5,9,12) tag=SETTING_OUTSIDE coxeter_verdict="no match" eq_5_1=None
 -> eq 5.1 (the spherical form) is never evaluated on the four survivors.

(c) /tmp/em/experiments/helix_setting.py:269 — the verdict that DOES exist is vs Coxeter groups
 "269: "survivor_unmatched": c["verdict"] == "no match","
 source of that verdict is the Coxeter-exponent test (CLAUDE.md:193 "tested against
 them: match / no match"), not the simplicial helix.

(d) /tmp/em/experiments/spherical_helix.py:19 — the spherical reading records no verdicts
 "19: Nothing is interpreted. Observer slots null."
 Its run outputs (runs/spherical_helix_seed0.json) carry keys bound/ring_reference/
 survivors/side_by_side/summary — no verdict field, no MATCH/NO_MATCH.

WO-I1.2 — RUN AS COMMITTED, NO CODE CHANGED
Repo: /tmp/em (JinnZ2/explorative-math @ 5d5ceb8)
Interp: Python 3.12.16
Cmd: python3 experiments/simplicial_helix.py
Exit: 0
Post-run `git status --porcelain`: empty — the script rewrote runs/simplicial_helix_seed0.json
and the result is byte-identical to the committed file.

Output, verbatim:
---
/tmp/em/runs/simplicial_helix_seed0.json
R3 reference: half turn, n=4: -9.43689570931383e-16 | full turn: 2.7605777499997406 | half turn, n=3: 2.484519974999766
 4D m=3 n=4 N= 4 turns [1, 2]: residuals [2.83, -4.0] holds False
 4D m=3 n=4 N= 5 turns [1, 2]: residuals [2.38, -1.47] holds False
 4D m=3 n=4 N= 8 turns [1, 3]: residuals [0.924, -0.383] holds False
 4D m=3 n=4 N= 30 turns [1, 11]: residuals [0.0225, -0.0225] holds False
 4D m=3 n=4 N= 30 turns [7, 13]: residuals [2.77, -2.77] holds False
 6D m=4 n=5 N= 6 turns [1, 2, 3]: residuals [2.6, -2.6, -1.47e-15] holds False
 6D m=4 n=5 N= 7 turns [1, 2, 3]: residuals [2.06, 0.262, -4.3] holds False
 6D m=4 n=5 N= 10 turns [1, 3, 5]: residuals [0.951, -0.588, -1.47e-15] holds False
 6D m=4 n=5 N= 12 turns [1, 3, 5]: residuals [0.598, 2.0, -4.6] holds False
 6D m=4 n=5 N= 18 turns [1, 5, 8]: residuals [0.196, 0.706, -3.66] holds False <-- unmatched
 6D m=4 n=5 N= 24 turns [1, 7, 12]: residuals [0.0858, -0.0858, -1.47e-15] holds False <-- unmatched
 6D m=4 n=5 N= 28 turns [1, 8, 13]: residuals [0.0547, 0.262, -2.55] holds False <-- unmatched
 6D m=4 n=5 N= 28 turns [5, 9, 12]: residuals [2.79, -1.9, -4.3] holds False <-- unmatched
 6D m=5 n=6 N= 6 turns [1, 2, 3]: residuals [3.0, -5.2, 6.0] holds False
 6D m=5 n=6 N= 7 turns [1, 2, 3]: residuals [2.74, -3.41, 1.52] holds False
 6D m=5 n=6 N= 12 turns [1, 3, 5]: residuals [0.966, -0.707, 0.259] holds False
 6D m=6 n=7 N= 7 turns [1, 2, 3]: residuals [3.04, -5.47, 6.82] holds False
SUMMARY {'chains': 17, 'holding_on_every_plane': 0, 'holding_on_no_plane': 14, 'planes_holding': 3, 'planes_holding_that_are_theta_90': 3, 'theta_90_note': 'at theta = 90 degrees both tangents are unbounded; the bounded form is 0 there for odd n', 'survivors': 4, 'survivors_holding_on_every_plane': 0, 'matched_holding_on_every_plane': 0, 'full_turn_reading_holding': 0}
---

WO-I1.3 — PREMISE CROSS-CHECK (read-only, no new claims)
Four survivors, not three: N=18 (1,5,8), N=24 (1,7,12), N=28 (1,8,13), N=28 (5,9,12)
— i.e. "N = 18, 24, 28" is three distinct N values across four chains.
"Not Coxeter / not reducible products": coxeter_verdict="no match" on all four.
"Not flat helices": survivors_holding_on_every_plane = 0.
All three premise legs hold against the logged data.
```

**What I need to finish WO-I0:** the two head SHAs (or branch names) for `WO-R1b` and `WO-S1`, plus where `audit/2026-11-24/reference/run_all.py` is supposed to live — it isn't in `JinnZ2/Simulators` on any ref or in any commit. If those live in a different repo, tell me which one and I'll run all four legs the same way.