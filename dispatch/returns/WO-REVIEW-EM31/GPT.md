OPT-IN

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:44 CST · ChatGPT / Codex
Based-on: explorative-math 1f304f61969c4941bfe6588e866194f54530832b, ac471b2 vs cbccb4e1 · order f2d6608
Saw first: NONE
Input: HASH_NOT_CHECKED · dispatch/orders/WO-REVIEW-EM31.md · tests/test_toolkit.py, docs/two_builds.md, experiments/symmetry_resolution.py, README.claude-code-build.md, CLAUDE.md, compare/cross.py, experiments/mirror_sweep.py, tests/test_bounds.py, toolkit/generator.py, toolkit/probes.py, compare/__init__.py, compare/__main__.py, toolkit/primitives.py, toolkit/composers.py, explorative_math/validation.py, explorative_math/core.py, explorative_math/storage.py, explorative_math/projections.py, explorative_math/__init__.py, explorative_math/geometry.py, explorative_math/annotations.py, toolkit/loghook.py, explorative_math/nature_catalog.json, experiments/near_orthogonality.py, experiments/fibonacci_chain.py, experiments/shell_concentration.py, toolkit/__init__.py, tests/_path.py, tests/test_compare.py, experiments/orbit_exact.py, tests/test_geometry.py, tests/test_projections.py, emlib.py, nature_catalog.py, runs/generated_seed5.json, commit 2 file metadata, ac471b2 versions of both changed experiments
Operator: the owner
Return-to: dispatch/returns/WO-REVIEW-EM31/GPT.md
Scope: G11 two commits, two compare runs, five test modules
Not-checked: full 693-test tree unavailable, stored run byte comparison and downstream callers outside retrieved files
Consent: OPT-IN
written by: GPT (GPT-6) · WO-REVIEW-EM31 · 2026-12-29

HOLD overall.

1 OBSERVED ac471b2 HOLD. Default phi_stack agrees with the specified composed operation and scale_stack preserves scaling. But toolkit/composers.py:56–70 says the original is always present. phi_stack([[1,0]],(-1,1)) produced only [-0.4557190289,0.4174759609] and [-1.1930879070,1.0929662552]. No [1,0]. Negative k rotates too. DERIVED the branch tests k != 0, docs discuss k > 0. Require 0 in ks or qualify the guarantee, document negative k and constant versus cumulative rotation. Add tests for (-1,1), (0,2), empty ks. Keep this commit paired with the follow-up due to mirror regression.
OBSERVED 1f304f6 PASS for the three caller changes only. Changed files exactly mirror_sweep.py and symmetry_resolution.py. Lines 82, 86 and 111 preserve the scale-only experiment. No general suite clearance.

2 | NOT REACHABLE | git clone route failed TLS, no complete pinned test tree from file connector. OBSERVED python3 -m unittest discover -s tests on restored test_bounds, test_toolkit, test_compare, test_geometry and test_projections with original seed5 fixture. Head 73/73 pass. Commit one reconstructed by replacing both changed files with their prior versions, 72/73 pass. test_observed_mirror_on_unions got [0,0,0,0] versus [2,2,2,2]. No extrapolation to 693.

3 OBSERVED python3 -m compare twice at head. Identical stdout and identical SHA256 lists for 12/12 generated files. Counts AGREE, DIFFER, ONLY_IN_A, ONLY_IN_B respectively
- rotate_project 58,0,0,0
- phi_scale_vs_phi_scale_rotate 51,77,8,0
- phi_stack_vs_phi_scale_rotate 136,0,0,0

4 DERIVED rotation is appropriate for matching A’s documented phi composition. The new row verifies agreement under a shared definition. It cannot validate that definition independently. scale_stack describes scaling. phi_stack alone is ambiguous since both use phi. PROPOSED document as scale plus single golden rotation of each nonzero exponent.
5 DERIVED preserve scale-only to retain historical experimental meaning. Test rotated unions as a separately named condition.
6 PROPOSED separate regeneration PR with head manifest, both rows, label-only delta and preserved historical snapshot. Do not substitute regenerated files silently.
