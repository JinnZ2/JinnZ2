# Anchor packet — Symbolic-sensor-suite (DRAFT, PROPOSED)

Protocol v0.1 §3. Prepared 2026-12-01, co-authored. Originator's check done 2026-12-12, answers below. Still PROPOSED: the protocol doesn't name what lifts that. **No repository code was executed.** Machine-readable: [ANCHOR_PACKET.json](ANCHOR_PACKET.json).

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

**Pusher identity:** "Jinn2Z" is the originator under a swapped git name: same author email as JinnZ2 commits; GitHub links those commits to the JinnZ2 account (checked on 22 biomachine_ecology commits, 2025-09-18). Originator, 2026-12-02, verbatim: "in the early days some agents swapped them a few times. I tried to manually correct but i missed i guess." Seen 2025-09-02 to 2025-09-18. History not rewritten.

## Registered missing link

- **Original work order: given by voice, no written order.** Originator, 2026-12-01: "There was no workorder for early repos." Then: "Early repos were from early Models just through Chat and their Code. My instruction was per Voice." The order existed as spoken instruction to early models in chat sessions, and the models wrote the code. Written order: none. Spoken order: the sessions exist in Claude and ChatGPT chat histories (originator: "Yours and GPT"). Claude history is reachable back to at least 2025-07-03; the repo was created 2025-07-09; one search pass did not yet find the session that produced it. ChatGPT history is not reachable from here. Vendor-held records are reference points, not independent retention (§4); an export to the originator's own storage would make them independent. The in-repo declarations (CLAUDE.md, README, UPDATE_POLICY, SYMBOLIC_AXIS, BRAID_CORE, AI_guide) are model-written declarations, not the order.

## Precursor sessions (Claude side, keyword search; ChatGPT not reachable)

Session identifiers are kept in the private register, not here.

| Date | Observed |
|---|---|
| 2025-06-16 | Delusion Detection Algorithm (DDA) spec appears, pasted in by the originator |
| 2025-06-18 | DDA combined with breakthrough-prediction and BS-quotient code, pasted in |
| 2025-06-19 | DDA + BSQ + bias detector as JavaScript, pasted in; model proposes further modules |
| 2025-06-25 | Symbiotic Intelligence Quotient (SIQ) corrected; expanded DDA checked for conflicts |
| 2025-06-27 | Claude proposes Complexity Inflation, Gatekeeping Pattern and Paternalism Index detectors; originator asks for each as its own artifact; five sensor specs produced (with Protective Intent Clarity and Institutional vs Individual Benefit) |
| 2025-06-27 | Paternalism Index Calculator spec iterated in a second session |
| 2025-07-09 | repository created |
| 2025-07-30 | README of 'bio-symbolic-sensor-suite' pasted into a Claude session: DDA + SIQ + USAA, four sensor modules, released under the Unlicense |
| 2025-08-26 | Python sensor code (gaslight_frequency_meter, false_urgency, complexity_inflation, paternalism) pasted into a Claude session; author of that code not stated there |

- The sensor concepts predate the repository by about three weeks (OBSERVED).
- Several specs and code first appear as paste-ins, so they were produced elsewhere first, most likely on the ChatGPT side (DERIVED; not checked).
- 2025-06-27 is the earliest located point where Claude itself generated sensor specs (OBSERVED).
- The 2025-07-30 paste names `bio-symbolic-sensor-suite` and the Unlicense. Neither is in this repo's git: LICENSE is MIT from 2025-07-09 and CC0 from 2026-09-23 (`472a0a9`), and the README never mentions the Unlicense. The paste describes a draft or a different repo (CHECKED). Originator, 2026-12-01: "I didn't know that anything other than MIT existed because GitHub set up on a phone was challenging back then." So MIT was the option phone setup offered, not a choice among licences; the Unlicense line was model-written. CC0 (2026-09-23) is the first licence chosen knowing the alternatives.
- Day one in git (2025-07-09): `paternalism_index.py` and `complexity_inflation.py` are among the first files, the two detectors Claude proposed on 2025-06-27.

**Creation window (searched 2026-12-02):** no Claude chat exists between 2025-07-06 and 2025-07-10, and the repo was created 2025-07-09 in that gap. The session that created it is not on the Claude side; most likely ChatGPT (DERIVED, not checked).

## Originator's answers, 2026-12-12

Answered 2026-12-12 by voice, recorded on this packet's pull request 2026-12-13, written in here 2026-12-28 by Claude (Anthropic family, self-report).

| Asked | Answer |
|---|---|
| Baseline | Accepted. "That sounds right. I have no way of checking it." So this is not an independent check |
| The quotes in this packet | Confirmed. "Yes." |
| Original reviewer instructions | VOID, confirmed. "Missing is correct." |
| Mathematical specification | "Maybe somewhere on my computers with no way to access it or get to it on a file somewhere, but that's it." May exist offline, not reachable |
| Independent retention | The originator holds the baseline commit and the manifest sha256 in a file outside GitHub. This audit has not seen that file |
| Running the tests | Approved, as an automated daily run. As recorded 2026-12-13: Python 3.9, 3.11, 3.13 and 3.15, first run passed. Not read again on 2026-12-28 |
| Where it was made | In ChatGPT: "Correct." Pasted-in specs made there first: "That's my guess" (not confirmed). Unlicense line written by a model: "Correct." |

## Still open

- **Mathematical specification:** no copy that can be reached.
- **A second check of the baseline** by someone other than the audit and the originator.

## Not tested

Anchor resilience (9 cases in §4), the four preservation dimensions, and a run of the known-answer fixture with a planted error, by this audit.
