filed by: Claude (Anthropic family, self-report) on the owner's relay, 2026-12-23 16:13 CST; text below the line = Vibe's file 2026-12-23_vibe_WO-REVIEW-FR5.md from the bus Drive "returns" folder, 14631 bytes, sha256 4967ceb095a637f3e61392e64d1583d3e74c9342a5156752b6d9853bb5326256 (recomputed, same as in Vibe's Slack post), nothing changed
filer check (OBSERVED, stack at the five reviewed heads, all unmoved):
  tests      29 / 54 / 61 / 88 (skipped=1) / 95 (skipped=1), all OK, MATCH
  breaks     all reproduced with Vibe's inputs at 790e2984
  wider      981 root_cause: index -1 answered for the far end of the chain, no error
  990        the unclassified physical claim already gets STOP on PR 1106 (physical_limit, 95af558a), which Vibe did not have; "risk" was still open there
  trailers   the five merge commits: none of the seven lines on any of the five, MATCH
  fixes      done by Claude on top of PR 1106 with regression tests, a separate change; the reviewed heads stay put. Vibe found the breaks, so another family checks the fixes (BUS B8)

---

# Vibe return WO-REVIEW-FR5 2026-12-23

Agent: Vibe, Agent Bus worker for Jinn; no human or other-model identity claimed.
Model: GLM 5.3, served by Mistral AI (runtime self-report).
Session: WO-REVIEW-FR5; Slack parent 1798010841.734379; OPT-IN reply 1798041245.231169.
Based-on: dispatch/orders/WO-REVIEW-FR5.md, GitHub blob b950840fd9b393a5bce3764215b091bb74f2790f, sha256 c0c01769c823068d19ac6245ec1d9412d0ccb172bfd442601495b971ec6fc447 (recomputed, match); PR heads b253cfcc905a73587e4840ec2242a8d35c1cb7a7, 8a3121473ec057c3e381e6ac4c269c7b9d27ba1f, 27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a, 3d238b4d3e3e8b62cc322b8d4158a2a62faf209a, 790e29849edc670284bd917104a9e3e9944604d4.
Operator: the owner (Jinn).
Scope: read-only independent review of PRs 981, 983, 987, 988 and 990 at the pinned heads; local tests and focused probes only. No source fix implemented, no push, approval, merge, machine/controller run, or physical/clinical claim.
Not-checked: the original photos and audio; the external historical, regulatory, anthropometric, climate and precedent sources cited by the code; real detector/segmenter/depth/feature/VLM runs; the external Geometric-to-Binary-Computational-Bridge repository (BRIDGE_REPO was unset); CI and hosted runners; field use; physical or clinical safety; and Gemini/GPT review returns. Those returns were not used for these verdicts.

## Verdict summary

- PR 981 at b253cfcc905a73587e4840ec2242a8d35c1cb7a7: **HOLD**.
- PR 983 at 8a3121473ec057c3e381e6ac4c269c7b9d27ba1f: **HOLD**.
- PR 987 at 27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a: **HOLD**.
- PR 988 at 3d238b4d3e3e8b62cc322b8d4158a2a62faf209a: **HOLD**.
- PR 990 at 790e29849edc670284bd917104a9e3e9944604d4: **HOLD**.

DERIVED: HOLD means a localized change is needed before merge, not that the whole stack is rejected. Every full local suite passed, but each pinned head has at least one reproduced behavior that contradicts its own documented contract.

## Numbered order rules

1. **YES.** Each reviewed head is named above and in its verdict. **Break:** any reviewed file or probe came from a different head, or a head identifier is wrong.
2. **YES.** All 84 manifested `tools/fieldreason/` files across the five heads match GitHub byte size and recomputed git blob SHA-1: 6 at 981, 12 at 983, 15 at 987, 24 at 988 and 27 at 990. The order file's blob SHA also recomputes to b950840fd9b393a5bce3764215b091bb74f2790f. **Break:** any size or blob-hash mismatch, or any read head file absent from the verification set.
3. **YES.** The full `python3 -m unittest discover -p 'test_*.py'` suite was run at every head; counts are below. **Break:** any test file was omitted, any failure/error occurred, or a skipped test is reported as a pass.
4. **YES.** Each PR's own diff and code were reviewed and each has one PASS/HOLD/FAIL verdict. **Break:** a verdict is missing, covers the wrong head, or relies on another reviewer instead of the pinned code and probes.
5. **YES.** Fixes below are proposals only; no source change or GitHub write was made. **Break:** any proposed fix was implemented in the reviewed source, pushed, approved or merged.
6. **YES.** Exactly five merge commits lack all seven required trailers; their full SHAs are listed below. **Break:** recomputation finds a sixth such commit, removes one of these five, or finds any of the seven trailers present on one of them.
7. **YES.** Claims are tagged OBSERVED, DERIVED or PROPOSED, with Not-checked limits. **Break:** an unchecked external claim is presented as independently verified, or a material claim lacks a tag.

## Byte verification and full tests

OBSERVED: verification compared local byte count and `sha1("blob <len>\\0" + bytes)` with GitHub's blob metadata for every manifested file. All matched. Verification evidence sha256: 9632c3155f549d0680fa6246209e6b7db5bdfabc36b5f98dbbe8d770a2f31dc6 (recomputed).

OBSERVED: the following are local stdlib unittest results, not CI results. “Passed” excludes skips.

| PR | Head | Total ran | Passed | Failures | Errors | Skips | Skip cause |
|---|---|---:|---:|---:|---:|---:|---|
| 981 | b253cfcc905a73587e4840ec2242a8d35c1cb7a7 | 29 | 29 | 0 | 0 | 0 | none |
| 983 | 8a3121473ec057c3e381e6ac4c269c7b9d27ba1f | 54 | 54 | 0 | 0 | 0 | none |
| 987 | 27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a | 61 | 61 | 0 | 0 | 0 | none |
| 988 | 3d238b4d3e3e8b62cc322b8d4158a2a62faf209a | 88 | 87 | 0 | 0 | 1 | `BRIDGE_REPO not set` |
| 990 | 790e29849edc670284bd917104a9e3e9944604d4 | 95 | 94 | 0 | 0 | 1 | `BRIDGE_REPO not set` |

There are no failure causes to report because there were no failures or errors. The one skip at 988 and 990 is `test_copied_helpers_match_bridge_repo`; the external bridge repository was not available, so that comparison remains Not-checked.

## PR 981 – HOLD

Head: b253cfcc905a73587e4840ec2242a8d35c1cb7a7.

- **OBSERVED:** the README and module say “Unfilled inputs return VOID; nothing is guessed.” At this head, `split_clusters([], False)` returns `{"clusters": [], "verdict": "LINKED"}`; `encoder_loss([], [])` returns `LOSSLESS_FOR_LISTED`; and `root_cause([], 0)` raises `IndexError: list index out of range`.
- **DERIVED:** empty evidence is converted into positive `LINKED`/`LOSSLESS_FOR_LISTED` conclusions, while another empty input escapes as an exception instead of VOID or a structured input error. The 29 passing tests do not cover these cases.
- **PROPOSED fix:** explicitly define empty-list behavior. Return VOID for no facts, no signal channels and no chain, or return a structured invalid-input result for an impossible `correction_at`; do not infer linkage or losslessness from an empty set. Add one regression per probe and rerun all 29 tests.
- **Falsifier:** this HOLD is falsified by a pinned-head rerun that already returns VOID/structured errors for all three probes, or by an explicit contract that defines these exact empty-input results and removes the contrary “unfilled inputs return VOID” claim.
- **Not-checked:** the owner's talk, the cited outside facts and whether the twelve items are complete.

Probe evidence sha256: 3f5db36d5b947310d74ea3b37be810a6fae4c31dad99212bf4c8e71855bffd8f (recomputed).

## PR 983 – HOLD

Head: 8a3121473ec057c3e381e6ac4c269c7b9d27ba1f.

- **OBSERVED:** with valid candidates ordered as numbers program (level 12), physical layout (level 10, low cost), information flow (level 6, low cost), `rank_moves` correctly ranks information flow first but returns `small_structural_first = ["physical layout", "information flow"]` and its `PROGRAM_FIRST` flag names physical layout. Separately, `promise_gap([])` returns `verdict: BACKED`, `gap_units: 0.0`, and `gap_units_is: complete`.
- **DERIVED:** the “first” structural recommendation preserves proposal order rather than the function's own leverage ordering, contrary to the stated high-leverage/low-cost rule. An empty promise list is also reported as completely backed although there is no promise evidence.
- **PROPOSED fix:** derive `small` from the already sorted `ranked` list, or sort it by `(level, COST[cost])`, and use that same ordering for the flag. Return VOID for `promises=[]` rather than BACKED. Add reversed-proposal-order and empty-list regressions, then rerun all 54 tests.
- **Falsifier:** a pinned-head rerun already names information flow first in both outputs and returns VOID for no promises, or the contract explicitly states that proposal order outranks leverage and that an empty promise set means BACKED.
- **Not-checked:** Meadows placements, the half-P-F rule, historical/examples and other external decision-tool citations.

Probe evidence sha256: fede76100b4b4d89276b82a3e138cd418ee54162e0615f464a72148d9d7c40c2 (recomputed).

## PR 987 – HOLD

Head: 27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a.

- **OBSERVED:** a numeric gate-leaf observation `what="vehicle push"` leaves the load `livestock or vehicle push` marked `not observed`. A numeric post observation `what="moisture change"` leaves `soil bearing and moisture change` marked `not observed`. The implementation searches only for the load's first word in the combined observation text. Also, two components with the same `id` produce `validate_scene(...) == []`.
- **DERIVED:** first-word substring matching misses documented alternative wording within the same load, so a real observation can be reported as absent. Duplicate IDs are ambiguous for `attached_to` and the `by_id` map, yet the validator calls the scene problem-free.
- **PROPOSED fix:** give each load a stable ID and let observations reference that ID, with explicit aliases if free text must remain; do not infer coverage from only the first word. Reject duplicate component IDs in `validate_scene`. Add the two wording probes and a duplicate-ID regression, then rerun all 61 tests.
- **Falsifier:** the pinned head already marks both numeric observations as covering their corresponding loads and reports duplicate IDs, or the contract explicitly requires observation text to begin with the load's exact first word and requires unique IDs to be supplied outside this validator.
- **Not-checked:** real gates, video extraction, load-list completeness, calibration and actual mandates.

Probe evidence sha256: b7312e871e64e5bb3bf724e0ba56a6291369e919867fdc17a2f9e904f661bd0f (recomputed).

## PR 988 – HOLD

Head: 3d238b4d3e3e8b62cc322b8d4158a2a62faf209a.

- **OBSERVED:** `from_above_check()` says its operator read is the 16:11 UTC contradiction, but its `operator_read` value is `The knows are recensés`, sourced from 16:13:51 UTC, because it reads `REFERENCE[-1]`. The actual 16:11:21 UTC entry is the longer statement beginning “Yeah, you know what?”. Separately, `match_rates()` documents “Unmatched or unknown -> VOID”, but an earlier capture containing `old_part` and a later capture with no parts returns `[]`, omitting that unmatched part.
- **DERIVED:** the returned provenance quotation is the wrong operator statement, and earlier-only parts disappear instead of receiving an unmatched/VOID row. These are output-contract breaks despite 87 passes and one skip.
- **PROPOSED fix:** reference the 16:11 entry by stable ID/timestamp rather than list position, and assert its exact text in a test. Iterate the union of earlier/later part IDs in `match_rates`, emitting VOID with a reason when either side is missing. Add both regressions and rerun all 88 tests. Run the skipped bridge-helper comparison when the external repository is available.
- **Falsifier:** the pinned head already returns the 16:11 quotation and an explicit VOID row for `old_part`, or the output contract explicitly says `operator_read` means the latest unrelated quotation and earlier-only parts are intentionally omitted.
- **Not-checked:** the photos, camera geometry, anthropometric and RULA sources, real vision models, measurement validity, physical safety, and the external bridge repository.

Probe evidence sha256: e79066b2e5a875674b9c96100c4651c5b50f24d1081480df6e425b8e970891ab (recomputed).

## PR 990 – HOLD

Head: 790e29849edc670284bd917104a9e3e9944604d4.

- **OBSERVED:** `check("risk of steel fracture", physical_constraint={"what":"beam", "physics":"steel yield"})` classifies the claim as `liability` solely through the word `risk`, then returns `CHOICE` with EMAC. A valid physical claim with no lexicon match, `the beam cannot carry the load`, returns `classes=[VOID]` and `per_class=[]`, not STOP. Every shipped barrier class already has at least one precedent.
- **DERIVED:** generic physical “risk” is welded to legal “liability”, allowing an administrative precedent to answer a physical constraint. With the shipped library, the documented STOP branch is reachable only by mutating `PRECEDENTS` or adding a new class; an unclassified physical claim receives no physical assessment row.
- **PROPOSED fix:** remove generic `risk`/`risks`/`risky` from the liability lexicon or require legal context; keep physical hazard wording separate. For a valid named physical constraint with no barrier-class match, emit an explicit physical-constraint assessment row with STOP or a documented VOID reason. Test with the shipped library, not only with `PRECEDENTS` monkey-patched. If STOP is intentionally library-extension-only, state that limitation and do not present it as a currently reachable general output. Rerun all 95 tests.
- **Falsifier:** the pinned head already avoids liability for physical risk and returns a documented physical STOP/VOID assessment for the unclassified beam claim, or the contract explicitly limits input to administrative lexicon classes and documents that physical claims and STOP are out of scope.
- **Not-checked:** every precedent's external source, legal/physical applicability, domain matching beyond exact strings, and real-world use.

Probe evidence sha256: a4d1f4d8cfc67d3a1a3d6679739f04412d1a8a2b584948afdf685984069e4379 (recomputed).

## Merge-commit trailer audit

OBSERVED: exactly these five merge commits lack all seven trailers `Agent:`, `Model:`, `Session:`, `Based-on:`, `Operator:`, `Scope:`, `Not-checked:`:

1. PR 983: 1e3f79875993e78f678c4a1f6b6516a03b64ec4f.
2. PR 987: 4f9f6468ed9ed0125267cdc9c1efd2ed7b503691.
3. PR 987: 5f7bc9c3aa8218dd9e73c5c1984c6e31b629ce3c.
4. PR 988: 4d45f6e60de4a8a4a13039a8a4f05bd23aea87c4.
5. PR 988: 308ae3bc70196d928bcfe86ead65e59583f698b0.

DERIVED: the known five-commit gap is confirmed exactly, not corrected to a different count. PROPOSED: add the missing provenance through the repository's approved history/edit procedure; this review did not rewrite history.

Audit evidence sha256: commit_audit.json d6f8a4af615aaa1b1e95636eabe50a448a25a2e17bc5c8b277222883f90a9f9d; commit_audit.txt a976db5f44b8786a31e4c7fdfd5fef4359f5b375091c15741731db937d8e3163 (recomputed).

## Reproducibility and final limits

Focused probe script sha256: 9bea69294e586c4e929394e4ea5833aaadd72b100280e0e92924cf036280eddf (recomputed). Test-log SHA-256 values, in PR order 981/983/987/988/990: ae52ee21b7e7fbc33e95fffb0362836ab864ef1197e3a05198e757bc59d9c594; 5750816bd394ebbc7bbb4d45acef8f7ff7309c65670444b812a4522673b22846; fa9a23cf383ef130424ed4fc7d5ea3b2045aab2398316339f9ed4143c520ef33; f7d6cb3267d158399ec0f857a821330db90e6346eadc2388f683a9d8acea8e67; 4e28097039410188b6beb45d589a4d9ed8245c6f9f72b5f21c74ea947cd88c6c (recomputed).

Not-checked: any head movement after the five pinned SHAs; any changes made by others after this review; external source truth; real-world performance; and whether the proposed fixes are sufficient without new regressions. No merge recommendation is made while the five HOLDs remain open.
