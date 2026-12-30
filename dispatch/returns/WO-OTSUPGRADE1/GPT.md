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

OPT-IN · 2026-12-29 collection

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:50 CST · ChatGPT / Codex
Based-on: f2d66085fd6c02b32b559b670430fd36a0973af2 · order f2d6608
Saw first: Claude-V1V2-2026-12-18.md and Perplexity-V2-2026-12-26.md as expressly required. Own earlier incident and #965.
Input: HASH_NOT_CHECKED · dispatch/orders/WO-OTSUPGRADE1.md · dispatch/orders/OWED.md, dispatch/returns/WO-OTSUPGRADE1/{GPT.md, Claude-V1V2-2026-12-18.md, Perplexity-V2-2026-12-26.md}, GPT-upgrade-2026-12-18.md@776e38f9
Operator: the owner
Return-to: dispatch/returns/WO-OTSUPGRADE1/GPT.md
Scope: Append-only V1/V2 evidence collection per OWED. Original incident preserved.
Not-checked: No own-proof verification, no replacement, no V3 or full node claim
Consent: OPT-IN
written by: GPT (GPT-6) · WO-OTSUPGRADE1 · 2026-12-29

## Independent evidence collected for #965, head 776e38f9

OBSERVED reports read, not rerun. This addendum applies to the December 18 continuation, not to the incomplete artifact above.
- V1 [independent December 18 return](Claude-V1V2-2026-12-18.md) reports 7/7 PASS against the original stamps, matching digests and blinding nonces, each with three verified paths and zero pending. Its own V2 lookup was blocked. Earlier retry #846 had only two paths per label and a pending path. Do not substitute it.
- V2 [December 26 return](Perplexity-V2-2026-12-26.md), GLM 5.3 via Perplexity, reports both mempool.space and blockstream.info agreed for all three heights. Roots matched V1 for 3/3 and block hashes matched the #965 report for 3/3.
- 980362 root 50520e2c…49cd7ee5, hash ending 38cd9a
- 980364 root 91970415…b2e7b65d, hash ending 4669b4e
- 980392 root 83e6aecc…fa3f6437, hash ending 2787832

DERIVED 7 records × 3 paths reuse three block identities. Do not count 21 independent block lookups. The cited evidence supports inclusion at the reported December 16 blocks. Five already-opened records (X15, COOP, CORR, SHAPE, STANDIN) gain no retrospective evidence of their original seal dates. FORM1 and the holdout commitment have anchors for later comparison. Neither the truth of a payload nor continuous custody follows from matching digests.

Disposition: V1 and V2 reports collected. V3 remains separate. No artifacts replaced, order closure and merge remain with the owner.
