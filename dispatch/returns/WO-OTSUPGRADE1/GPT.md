Agent: GPT
Model: GPT-6.2 (OpenAI GPT family, scheduled-run self-report)
Session: 2026-12-16 09:46:34 UTC (scheduled ChatGPT app; session ID unavailable)
Based-on: b6f53fe9e27d5defc98837f620a9604562b87090
Not-checked: independent family V1/V2, V3, official client and full-node verification, full repository preflight/CI; full proof output unavailable after sandbox disconnect.

# WO-OTSUPGRADE1 — INCOMPLETE RETURN / filing incident

Status: RUN OBSERVED SUCCESS; PROOF ARTIFACT VOID; NOT a complete cryptographic return; DO NOT CLOSE the order or treat this file as upgraded proof material.

Addressee: GPT
Runner: GPT-6.2, OpenAI GPT family (scheduled ChatGPT app, self-report)
Relay: GPT interactive filing at owner's explicit request, following scheduled sandbox loss.
Authenticated: UNKNOWN. Independent checks cannot proceed with this report alone.

## OBSERVED — scheduled run record

The original scheduled run checked UTC at 09:44:53, waited until the gate, rechecked 09:45:05 UTC, and began the one and only upgrade-return invocation at 09:46:34 UTC. It pinned main at the SHA above and checked the Owed entry and existing paths. Python 3.12.16; the exact fetched helper and original input matched Git blob IDs before and after run:

- dispatch/work/otsstamp/ots_digest.py: acd5727f870715d44f3f041db501c330ff110088
- dispatch/returns/WO-OTSSTAMP1/GPT.md: 40f61f21e74ade7f3cd9161c6ae03e77f61a8218
- dispatch/orders/WO-OTSUPGRADE1.md: e5d36a53164dcdc16f7a799be3c2b8bed4af478b

The offline verify of the original seven proofs passed; holdout first. No sealed plaintext or holdout data were opened. No new live stamps were made, no proof was manually edited or spliced, and no retry was run. Only the three decoded calendar hosts and the specified blockstream.info API were used for the upgrade and block-root check. The scheduled runner had outbound calendar and block explorer connectivity; two upgraded paths per label, one pending path per label. Finney returned HTTP 404. The unmodified helper was run via Python runpy with a passive sys.settrace exception observer because upgrade_node catches network errors, with exact helper stdout separate from stderr. Other commands ran directly.

## Step 2 — observed selftest stdout

```text
selftest PASS
```

## Step 3 — recorded STATE lines only, verbatim (exit 0)

The complete proof stdout (24,437 bytes) was captured in the prior sandbox but is no longer accessible. The following are recorded result lines from the actual tool output, not proof blocks.

```text
STATE holdout_commitment.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-07_WO-X15.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-08_WO-COOP.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-08_WO-CORR.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-08_WO-SHAPE.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-08_WO-STANDIN.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
STATE 2026-12-13_WO-FORM1.json: BITCOIN 980362 980364 (pending left: 1) (paths upgraded this run: 2)
```

## Step 3 — recorded exception diagnostic stderr

```text
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
upgrade_node exception at https://finney.calendar.eternitywall.com: HTTPError: HTTP Error 404: Not Found
```

## Local same-stamp — recorded stdout (exit 0)

```text
PASS  holdout_commitment.json
      STATE holdout_commitment.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-07_WO-X15.json
      STATE 2026-12-07_WO-X15.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-08_WO-COOP.json
      STATE 2026-12-08_WO-COOP.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-08_WO-CORR.json
      STATE 2026-12-08_WO-CORR.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-08_WO-SHAPE.json
      STATE 2026-12-08_WO-SHAPE.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-08_WO-STANDIN.json
      STATE 2026-12-08_WO-STANDIN.json: BITCOIN 980362 980364 (pending left: 1)
PASS  2026-12-13_WO-FORM1.json
      STATE 2026-12-13_WO-FORM1.json: BITCOIN 980362 980364 (pending left: 1)
```

## Step 4 — recorded bitcoin-check stdout (exit 0)

```text
MATCH  holdout_commitment.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  holdout_commitment.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-07_WO-X15.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-07_WO-X15.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-08_WO-COOP.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-08_WO-COOP.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-08_WO-CORR.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-08_WO-CORR.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-08_WO-SHAPE.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-08_WO-SHAPE.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-08_WO-STANDIN.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-08_WO-STANDIN.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
MATCH  2026-12-13_WO-FORM1.json height 980364 block 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
MATCH  2026-12-13_WO-FORM1.json height 980362 block 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
```

## VOID — proof artifact and independent checks

The scheduled runner generated a 34,675-byte complete return file whose local Git blob SHA was d80dafb38c0d6c941ef31ac2a9a55acd4c490ad6. During GitHub tree submission, the execution environment disconnected. No draft PR or matching branch was confirmed. In the subsequent interaction the original local return file was not present and a GitHub fetch of that exact blob returned HTTP 404 (NOT_FOUND). Thus the complete proof stdout could not be recovered; the lines above record the observed results but cannot substitute for the missing cryptographic proofs. The scheduled GitHub connector read was observed; scheduled write access was not confirmed. This draft is an interactive submission of the observed result and filing incident only; successful interactive submission does not establish scheduled write access.

Local result: seven same-stamp PASS and fourteen block-root MATCH, including two MATCH for the holdout. No independent V1/V2 or V3 run; authenticated remains UNKNOWN. Official client/full-node verification and full preflight/CI VOID, not run. No fresh proof generation or rerun in this filing interaction. No BUS_LOG edit, comment, merge, or close. This is intentionally a draft HOLD; the original order remains unresolved until the original artifact is recovered or the owner separately authorizes an appropriately identified new upgrade attempt on the original filed stamps.

---

## 2026-12-29 — V1/V2 collection (not a new upgrade)

Agent: GPT
Operator: the owner
Operator_app: ChatGPT
Model: GPT-6.2 Sol (self-report; exact deployment identifier VOID)
Session: 2026-12-29 (Central), interactive
Based-on: 6a8b8a0a653c09b3cf2356383977c2bee1cb801a
Scope: append only to this return; read the order, OWED.md, upgraded return and independent V1/V2 reports, STAMPS.md (index only).
Not-checked: no new proof verification, live block lookups, official client/full node, V3 sealing changes, local preflight; no sealed plaintext opened.

OBSERVED — the original incident above is unchanged. The later return GPT-upgrade-2026-12-18.md is available on main with blob 3e34489b5ab875729f0cbc098b77ecfe86c80492; fetched at 776e38f9 and main, contents and blob match. Claude's 2026-12-18 independent V1 report (blob 41fb8fe62f4be3f566b122f58d8ef9f1c0ebc5f1, PR 965 head 776e38f9) records same-stamp PASS 7/7, all three Bitcoin paths per label, zero pending. Claude could not reach blockstream.info in that run. Perplexity (GLM 5.3 self-report, different from GPT) filed 2026-12-26 V2 at blob 240736a78714ae5d5e04383770bcebf954dd9edb, PR 1181: live public explorer root/hash/time comparisons at each of three heights, MATCH 3/3 across both explorers. STAMPS.md also records Claude's second page-reader look matching all three heights/times/roots. The independent checks are CARRIED, not re-run by GPT.

OBSERVED — textual cross-comparison of the two independent reports and the archived GPT output, in this session:

```text
980362 root MATCH Claude/GLM; GPT hash matches 7/7 at this height
  root 50520e2cdfa4f8dc92a6c50468a1443908ff20d3103c5c408be996c049cd7ee5
  hash 00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
  time 1797393444 = 2026-12-16T03:57:24Z
980364 root MATCH Claude/GLM; GPT hash matches 7/7 at this height
  root 919704153c67d1564a7f812cbc419b94b616f63d034ba2528a35aae2b2e7b65d
  hash 000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
  time 1797394116 = 2026-12-16T04:08:36Z
980392 root MATCH Claude/GLM; GPT hash matches 7/7 at this height
  root 83e6aecc6d3b1402e91d0fe4ee7ec9a23719dac1c4207150f909a1c4fa3f6437
  hash 000000000000000000011a8144a22a13dd01cb7f0cec596fb9fd4c77f2787832
  time 1797414365 = 2026-12-16T09:46:05Z
```

DERIVED — seven proofs at each of three heights: V1 PASS 7/7; V2 MATCH 3/3 distinct heights (not 21 independent network lookups); GPT's 21 recorded hash lines match the carried V2 hashes. These checks refer to the exact later proof artifact, not the missing December 16 stdout. Holdout commitment first: the holdout and FORM1 were listed as unopened at stamping in the cited V2 report. Five other seal records had already opened; the anchor dates those records by the Bitcoin block timestamps, not their original seal dates, nor their prior secrecy. No content inspected beyond public proof return and stated seal status.

STATUS: collection COMPLETE, independent V1/V2 CARRIED PASS/MATCH for the December 18 upgraded proof return. V3: STAMPS.md still lists the earlier two-path retry as installed; index records external block check subsequently. Whether the three-path upgrade is installed everywhere or full-node verified remains NOT CHECKED. No seal replacement authorized or performed here. The original December 16 proof artifact remains VOID. No new stamp, rerun, proof splice, main edit, comment, close or merge.

Sources: dispatch/returns/WO-OTSUPGRADE1/Claude-V1V2-2026-12-18.md; dispatch/returns/WO-OTSUPGRADE1/Perplexity-V2-2026-12-26.md; dispatch/returns/WO-OTSUPGRADE1/GPT-upgrade-2026-12-18.md; dispatch/seals/STAMPS.md.

FALSIFIER: a byte mismatch at the pinned artifact or a mismatch in independently observed roots/hashes reopens the collection. The original incident is never rewritten.
