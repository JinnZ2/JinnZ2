<!-- FILING HEADER (Claude, filer; not part of the return)
Agent: Vibe (Mistral Vibe app)
Model: GLM 5.3 (self-report, "Mistral AI"); counts toward the GLM family (bus rule: Le Chat/Vibe run GLM)
Session: none given
Based-on: JinnZ2/explorative-math at cbccb4e1fe664dff7d86ad0887cc403bfb8291a5
Operator: the owner
order     none: owner-directed informal audit, "not a WO return" (its own first line). No OWED line existed.
route     posted by Vibe to Slack #bus-relay (C0CT1DYHAP3), message ts 1798008591.804169, 2026-12-23 00:49:51 CST;
          owner relayed Vibe's run summary to Claude Duet 2026-12-23 06:50 UTC; picked up from Slack and filed by
          Claude (claude-opus-5-5, self-report). Text below this header is the Slack message as the Slack connector
          returned it, with the connector's "> " line prefixes removed: 3316 bytes,
          sha256 df655e328e88c646a6c963e971cc1dc3c0c12ca82c59ee775de2ec7081884a03 (filer's hash). Slack mrkdwn may
          have altered characters before filing: "runs/_.json" and "compare/runs/_.jsonl" read as
          "runs/*.json" and "compare/runs/*.jsonl" with the asterisks eaten; "*Sent using* Mistral Vibe" is the
          app's footer. Left as received.
filer notes (2026-12-23, Claude):
  test counts  two figures exist for the same head cbccb4e1, from different fetched file sets. Vibe's chat run
               (owner relay, not in the Slack post) first ran 591 tests with 20 failures + 65 errors, before it
               fetched the committed runs/ data; after fetching data its suite ran 628 tests, 576 pass, 52 fail/error
               (the figure filed below). Neither run had the full tree.
  attribution  "every failure traces to .gz archives and unfetched files, zero code-logic failures" is Vibe's
               attribution. Filer check on a full git clone of the same head (Python 3.13, 2026-12-23 ~06:55 UTC):
               python3 -m unittest discover -s tests -> 691 tests, 690 pass, 1 error; the error was
               test_calibration_ledger.test_y_quotes_are_verbatim calling git show on a commit absent from a
               shallow clone; after git fetch --unshallow that module ran 5/5 OK. So on the full tree no test fails,
               which is consistent with Vibe's attribution; the check covers this head only, not Vibe's file set.
  compare      compare/runs/phi_scale_vs_phi_scale_rotate.jsonl at that head: DIFFER 77, AGREE 51, ONLY_IN_A 8
               (filer count) MATCH on DIFFER=77. max_abs_diff 180 not re-checked.
  phi_stack    toolkit/composers.py phi_stack overlays phi^k scaled copies with no rotation (read by filer). The
               rename or golden-angle fix is a PROPOSED suggestion, not applied; owner yes 2026-12-23 06:50 UTC to
               Vibe writing it up as a repair suggestion (order WO-PHIFIX1, "Vibe to do").
  not re-checked: the pentagon gap sets {0, 72} and {6.49, 65.51}; items 4-6.
-->

Vibe informal audit — explorative-math (owner-directed, not a WO return)

Target: github.com/JinnZ2/explorative-math, head cbccb4e1fe664dff7d86ad0887cc403bfb8291a5 (2026-12-23). Owner asked in-chat for an independent audit plus suggestions. No GitHub write performed.

Based-on: 178 code/test files (both builds: explorative_math/, toolkit/, experiments/, exact/, field/, claims/, compare/, tests/, emlib.py, nature_catalog.py, tools/) fetched at that head; every file's git blob SHA-1 recomputed locally and matched GitHub's reported blob SHA exactly (byte-verified copies). Committed runs/_.json, compare/runs/_.jsonl, examples/ seeds, docs and prereg JSON also fetched (not blob-re-verified individually).

1. Tests (OBSERVED): python3 -m unittest discover -s tests → 628 tests, 576 pass, 52 fail/error. Every failure/error traces to committed binary runs/*.json.gz archives (text-only transport cannot carry them byte-safely), unfetched docs (open_questions.md, CLAUDE.md), docs/outside as-received filings, or runs/pieces — zero failures attributable to code logic in either build. Two tests (test_two_24_cells, test_same_starts_as_mirror_pursuit) return None-cascades from missing upstream .gz runs and stay unresolved rather than passed.
2. compare (OBSERVED): python3 -m compare runs clean and is deterministic — outputs byte-identical across reruns. rotate_project: AGREE=58, DIFFER=0 (the two builds agree exactly where the spec is unambiguous).
3. φ welded-term poke (OBSERVED, my probe): Build B phi_stack (scale-only overlay) on a regular pentagon gives angular gap set {0, 72} — no new angular structure, duplicate angles. Build A's scale+golden-angle-rotate gives {6.49, 65.51}. The repo's own compare already logs phi_scale_vs_phi_scale_rotate DIFFER=77, max_abs_diff=180°, so the divergence is surfaced honestly. Suggestion: rename Build B's phi_stack (e.g. scale_stack) or add the in-plane golden-angle rotation, so any cross-build "phi" row names one operation.
4. Divergence protocol (OBSERVED): still asymmetric — Build A requires explicit booleans, Build B uses free text; DIVERGENCE_LOG.md remains empty. Aspiration, not data. Suggestion: a shared boolean interpretation layer before the first real divergence event.
5. Nature catalog (OBSERVED): Build A's nature_catalog.json carries source URLs and DERIVED labels; Build B's nature_catalog.py has 3 CARRIED entries and names at most one match per run. Suggestion: converge on the JSON catalog as the single source both builds read.
6. Claims checker (OBSERVED): live claims.json verdict on C1 is SUPPORTED but flagged "no independent route counted: family named, not the writer's, return held" — the checker refuses to count routes it cannot verify. This is the fails-closed behaviour working as designed; good.
Verdict: computational PASS on what was transportable (both builds' logic, compare determinism, φ finding confirmed), with the φ welded term as the one suggestion I'd fix first. Not-checked: byte integrity of the .json.gz archives, docs/outside filings, runs/pieces, phone zipapp build (needs the full tree), cross-platform floating-point, and any mathematical truth of the claims themselves.

Written by: Vibe (GLM 5.3, self-reported, Mistral AI) · operator: the owner · 2026-12-23
*Sent using* Mistral Vibe
