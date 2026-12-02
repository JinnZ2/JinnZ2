# Anchor packet — Symbolic-sensor-suite (DRAFT, PROPOSED)

Protocol v0.1 §3. Prepared 2026-12-01, co-authored. Awaiting the originator's check. **No repository code was executed.** Machine-readable: [ANCHOR_PACKET.json](ANCHOR_PACKET.json).

## Registered (OBSERVED)

| Item | Value |
|---|---|
| Baseline | [`44d8184`](https://github.com/JinnZ2/Symbolic-sensor-suite/commit/44d8184bc7a8f4c4b933c4b6901833d8089fb136), 2026-11-24, 168 files |
| Manifest | [MANIFEST.json](MANIFEST.json): path, git blob, sha256, bytes per file. Manifest sha256 `f7273e065dcf586016f0a84de6ca941c25612339e9967101441b1b2fb67c7477` |
| Cross-check | All 168 blobs match the earlier tree snapshot (`../Symbolic-sensor-suite-tree.json`); 0 mismatches, 0 missing |
| Drift since baseline | 1 commit to `a4a4a52`: `AUDIT_LINK.md` added, `README.md` modified, `audit/PROJECT_STATUS.json` added. Audit-link documentation only; the anchor stays at the baseline |
| Dependencies | `requirements.txt`: "# No dependencies yet". Python version not declared |
| CI | `.github/workflows/json-lint.yml` parses `seed/sensors/**/*.json` with jq. It does not run the test and does not check JSON outside `seed/sensors`. `github/workflows/stability-pulse.yml` sits under `github/`, not `.github/`, so GitHub never runs it |
| Known-answer fixture | `sensors/AI/tests/test_consistency_guard.py`: an assert and a deny on the same text (case-insensitive) → conflicts non-empty, `0 <= score < 1`. The test uses inline claims; `fixtures/tiny_claims.jsonl` is not referenced by it. Not run by CI. Execution: NOT_TESTED |
| Declared limitations | All sensors provisional until cross-node review and temporal recheck; default `confidence 0.50`, `recheck_days 30`; `seed/` early-stage, low confidence (CLAUDE.md) |
| Lineage | 215 commits to the baseline from `9502eca` (2025-07-09). Pushers: JinnZ2 162, Jinn2Z 45, Claude 8. Co-Authored-By trailers: Claude Opus 5.5 ×4, Claude Opus 5 ×2. Declared authorship: JinnZ2 × ChatGPT/GPT-5 × Claude threads. Git author = pusher; content was translated through models |

## Registered missing link

- **Original work order: given by voice, no written order.** Originator, 2026-12-01: "There was no workorder for early repos." Then: "Early repos were from early Models just through Chat and their Code. My instruction was per Voice." The order existed as spoken instruction to early models in chat sessions, and the models wrote the code. Written order: none. Spoken order: the sessions exist in Claude and ChatGPT chat histories (originator: "Yours and GPT"). Claude history is reachable back to at least 2025-07-03; the repo was created 2025-07-09; one search pass did not yet find the session that produced it. ChatGPT history is not reachable from here. Vendor-held records are reference points, not independent retention (§4); an export to the originator's own storage would make them independent. The in-repo declarations (CLAUDE.md, README, UPDATE_POLICY, SYMBOLIC_AXIS, BRAID_CORE, AI_guide) are model-written declarations, not the order.

## Open — VOID until supplied

- **Mathematical specification:** not located as a separate artifact.
- **Original reviewer instructions:** originator.
- **Independent retention:** originator. Hold the baseline SHA and the manifest sha256 above outside GitHub (local server), with the date.
- **Python version / execution conditions** for running the fixture.

## Not tested

Anchor resilience (9 cases in §4), the four preservation dimensions, and execution of the known-answer fixture. Running the fixture is the next step once execution is authorized.
