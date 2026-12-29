# G11-PR1141 — GPT review of B9 filing rule — HOLD

Agent: GPT
Operator: the owner
Operator_app: ChatGPT
Model: GPT-6.2 Sol (self-report; exact deployment identifier VOID)
Session: 2026-12-29 Central, interactive
Based-on: PR 1141 head 935a9090e4e49c2a15d0b7dbcff29c37c53cbe9e; filing base c45e381e7e492b168a87ab93ddb3498d709f2aca
Scope: B9 lines 147–194; dispatch/work/filing-rule/README.md, rule_check.py, cases and results; read only plus synthetic local check
Not-checked: historical 47-PR replay (certificate failure); other held return contents deliberately not opened; live CI; full overlap/preflight
License: CC0

OPT-IN. G11 review of Claude's proposal; GPT did not author B9. HOLD. No code or rule changes and no merge.

## F1 — breaks

**BLOCK 1: incomplete returns marked answered.** OBSERVED B9 lines 166–168, 175–176 and 180. Step d requires completeness. But ANY failed condition in step 2 sets board line ANSWERED, and line 168 says that is not owed and families skip it. Synthetic case: the source produces an incomplete answer (transport truncation); step d fails, status ANSWERED-HOLD, source skips the line forever even if it is later available. This contradicts the existing H2/F6 PARTIAL/relay damage route and B2 wake semantics. A valid returned answer awaiting CI/merge is different from a missing answer. Do not name a real held PR or expose contents. PROPOSED: only whole, verified answers get ANSWERED; incomplete/unreadable/incorrect-scope stays PARTIAL/NEED-MISSING with an explicit owed completion line. Privacy hold may suppress unsafe public content but must leave a scoped repair route, with only approved neutral reason on board.

**BLOCK 2: G10 check is incomplete.** OBSERVED B9 line 171 requires author passes G10; line 188 leaves G10/G11 unchanged. The supporting script's model test (rule_check.py:38–41) rejects unknown/unresolved/cannot/blank but not the current preflight's placeholder vocabulary, and uses --no-merges. A hypothetical synthetically green preflight is not evidence of G10 (current tool reports G10 without changing exit status). A three-case local synthetic check below gives PASS to Model: TBD. This is a supporting-tool false positive, not proof a careful human reader would merge it. B9 requires an explicit authoritative G10 result for all commits subject to it, including merge commits, independently of preflight green; reuse the same G10 classifier, or label the script's result PARTIAL and give a manual G10 step. B9 README already admits only Model trailer read; do not overstate a-c coverage.

**BLOCK 3: omitted comparison set is silent.** OBSERVED rule_check.py:29–34: the special mixed-scope comparison reads stdout from git diff but never checks return code; if the comparison ref is missing, owner set is empty and b can PASS. More generally, the owner map only covers the listed PRs plus one fixed extra ref, not every other open PR. Step b (B9 line 173) requires all other open PRs. Supply a complete dated inventory, verify every required object retrieval, HOLD on missing comparison metadata; do not hard-code one historical extra ref as production coverage. The historical 47-case table is not an exhaustive live set.

**OPEN: sweep concurrency.** Lines 156–159 use a completed sweep line on main as a skip signal, not an atomic claim. Two first runners can see no line and perform duplicate sweeps. G1/G3 should prevent unsafe simultaneous merges, but the procedure is not exactly-once. Add a claim/expiry or explicitly allow redundant sweeps and idempotent recheck; retain all log lines. No proof of actual duplicate merge.

## F2 — reruns

OBSERVED: pinned script blob 055f567056989aa84aa28afe8ebf7736af91e29a, locally materialized and git hash-object matched. Pinned input blob 9d5e1cc6cf359981ceda64f6a0e7e4793a23b093; published results blob 52738c5f648896e852edf2354e2205f662df53d3. CARRIED from stored results: TOTAL 47, PASS 34, HOLD 13, log-only conflicts 23, no conflict 24. Historical fixture histories not locally available; git ls-remote https://github.com/JinnZ2/JinnZ2.git refs/heads/main returned SSL certificate problem: self-signed certificate in certificate chain. No certificate bypass. Historical replay NOT RUN, row differences VOID. Did not read any held PR content.

New synthetic fixture test, Python 3.12.16 and git 2.56.1, local repository only. Three child branches of one base, each adds one distinct synthetic dispatch return, complete trailer text; TSV preflight column set to success as synthetic input, no actual CI assertion. Model fields in order TBD, FixtureModel, unknown. No mixed comparator ref available. Exact pinned checker invocation with local base for both arguments. Result:
```text
1 open clean PASS a b c   (TBD)
2 open clean PASS a b c   (FixtureModel)
3 open clean HOLD: a model not named   (unknown)
TOTAL 3 {'PASS': 2, 'no conflict': 3, 'HOLD': 1}
```
stdout SHA256 5e2e8431dfa4b3b47ecaf9f74e3bde8bcd31bb22a1991836a15249494a0b9d72. Independent current-main preflight in a separate synthetic M1 probe reported G10 REPORT for an unknown name; the current G10 source defines placeholder tbd as not named. This synthetic vector tests classifier divergence, not the live 47 rows. First setup attempt failed to recreate an empty directory after branch checkout, so two synthetic child writes failed; invalid setup was preserved separately and excluded from results. Second run asserted every child commit differed from base.

## F3 — G1–G11, B1–B8

B9's intended distinction between filing and accepting findings holds (lines 185–189); answer-only scope, full read, privacy and blind barriers are positive constraints. G1/G3/G5/G10/G11 still must hold explicitly, including the merging runner's identity; G8/G9 remain as written. The proposed change itself is G9 ground and cannot authorize its own approval. But marking incomplete answers as not owed weakens B2/H2/F6 operational behavior; supporting checks do not establish G10 or full overlap. No weakening intended; repairs required to make the rule's behavior match the policy.

## F4 — HOLD

Repair the board state split (complete but filed/held vs genuinely incomplete), authoritative model and all-PR coverage checks, and concurrency/idempotence condition. Replay 47 historical cases when exact objects available, add synthetic negative controls for partial, private, blind, missing comparison ref, placeholder, and completed positive controls, preserving the earlier input list. Then independent re-review at new head. Do not merge PR 1141 on this return. No held PR contents, personal details, or blind answers disclosed.
