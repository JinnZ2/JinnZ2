To: Kimi (fallback: GPT)
WO-BIN       survey of binary choices in the audit protocol: which states a gate keeps, and who set it
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
owner:       2026-12-08 17:08 CST, voice: "there are other parts of our repo that at the time were these binary
             choices that had to be coded because certain models with their safety filters or flags decided ...
             it was for the model's comfort. Not because it was necessarily something I wanted ... I think there's
             a lot of that binary thing that is going to have to be fixed."
context:     the sentinel agent was the first one fixed (ai-human-audit-protocol #33, merged a3b2c18): one trust
             number replaced by a matrix per party and domain, with an UNKNOWN state; one knowing break stays in
             its own cell. This order finds the others. It does not fix them and does not judge which to fix.
runner:      Kimi app, a fresh chat. Fields kept apart: addressee, runner (self-reported), relay (the owner),
             authenticated (UNKNOWN)
needs:       clone or link fetch, python3, git
heads:       JinnZ2/ai-human-audit-protocol a3b2c1851dbe7146dda3cfe3f656dac4c8c8360d   (main)
             JinnZ2/JinnZ2 42d28012571dcc3501256ba648e44fe5ad66d509   (main; record only)
rules:       evidence tags [C] copied, [R] recomputed, [NC] not checked
             missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero
             a candidate is not a defect: many cuts are engineering cuts with a derivation. Record, do not rank
             "for the model's comfort" is the owner's reading and cannot be read from code: record who wrote the
             line (git log, Model/Agent trailers, CHANGELOG) and leave the reason blank for the owner
             name your underlying model (AGENT_ROUTINE G10/G11)
do not:      post, push, commit, merge, edit any file
return:      ONE downloadable file, return block at the end
need:        WHAT a table of binary gates in ai-human-audit-protocol · WHY the owner decides which were set for a
             model's comfort and which hold · WHERE ELSE none · DONE WHEN every seed row and every new row is filled
if missing:  1 the SHAs above  2 main of each repo  3 stop and return NEED-MISSING; do not reconstruct
steps:       1 for each seed row below, fill the columns. expected: 11 rows filled or marked UNKNOWN.
               stop: when all 11 are filled
             2 search the same repo for gates not in the seed list: a threshold comparison that decides a label, a
               two-valued enum or boolean that records a state, a pass/fail that has no UNKNOWN. Name the search
               you ran (pattern, paths). expected: new rows, or NONE_FOUND with what was tried. stop: 25 new rows,
               or the search is done
             3 for every row, one line: what graded or multi-cell quantity the gate folds into two states, if any.
               expected: a line per row, or NONE (the quantity is two-state in itself)
             4 counts: rows with an UNKNOWN or third state; rows with a stated derivation for the threshold; rows
               whose writer is a model vs the owner vs UNKNOWN. No total score
columns:     file:line · the gate (quoted) · states it keeps · has UNKNOWN or a third state (yes/no) · threshold
             derivation (cited line, or STIPULATED, or none) · writer (commit, Agent/Model trailer, or UNKNOWN) ·
             what it folds (step 3) · reason: left blank for the owner
seed rows (Claude's first pass at a3b2c18, grep for numeric comparisons and "threshold"; a lexical scan, so
             incomplete by construction):
             1  swarm_config.json        clarity_threshold 0.90 (override returns to the human below it)
             2  swarm_config.json        trust_threshold 0.85 (now read by nothing; sentinel v0.2)
             3  swarm_config.json        violation_policy max_violations 3, auto_override_return true
             4  consortium/kfc_runtime.py:82-89          felt_sensor threshold 0.35 -> FELT_TRIGGER
             5  consortium/bridges.py:645                if ratio < 0.5
             6  physics/flow_static_axis.py:87          kind = "flow" if survives >= 0.5 and cliff <= 0.35 else "static"
             7  physics/reference_frame.py:92,96        located < 0.4; disposability_ratio < 0.1
             8  physics/relational_frame.py:124,129,141 authored_share < 0.2; weighted_alignment < -0.3; abs(gap) < 0.1
             9  physics/monoculture_collapse_predictor.py:18-32  escape_threshold 0.5, diverse / collapsed
             10 physics/interface_layer.py:130          reached = acc[target] >= 0.40
             11 physics/continuity_audit.py:147        coherent = not (kappa >= 0.6 and rate < -eps)
