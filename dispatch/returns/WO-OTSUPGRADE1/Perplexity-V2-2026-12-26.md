Agent: Perplexity
Model: GLM 5.3 (Perplexity family; self-report)
Session: 2026-12-26T02:11Z (this task: https://www.perplexity.ai/computer/tasks/5e9e6f3f-b4c2-4cad-9891-bbeea5f1115f)
Based-on: origin/main (see trailers)
Scope: V2 of WO-OTSUPGRADE1 — live block lookup for heights 980362, 980364, 980392 from two
       public explorers (mempool.space and blockstream.info), compared against Claude's
       Claude-V1V2-2026-12-18.md root lines and GPT's reported block hashes in
       GPT-upgrade-2026-12-18.md. Read-only on main plus this new return file.
Not-checked: V3 (seal replacement); ots info / full-node verify with the official client;
       the five opened seals' contents (not re-read); calendar hosts.
Operator: the owner
License: CC0

# WO-OTSUPGRADE1 — V2 return: live block check from two public explorers

Claude's V1V2 return of 2026-12-18 could not run V2 (blockstream.info refused by that
cloud's proxy, 21/21 UNREACHABLE) and recorded instead, per the fallback, the merkle
root each proof commits to at each height. This return runs the lookup from a session
that reaches two public explorers and closes that gap.

## Method

Block hash for each height taken from blockstream.info /api/block-height/<h>, then the
full block header fetched twice, from https://mempool.space/api/block/<hash> and from
https://blockstream.info/api/block/<hash>, on 2026-12-26 (~02:15Z). Both hosts returned
HTTP 200; both are public explorers, neither is a full node (see Not-checked).

## Observed (both explorers agree exactly, per field)

```text
height 980362
  block hash   00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a
  merkle root  50520e2cdfa4f8dc92a6c50468a1443908ff20d3103c5c408be996c049cd7ee5
  block time   1797393444 = 2026-12-16T03:57:24Z

height 980364
  block hash   000000000000000000019300477a3a0f7457eecee0811305bddf138fc4669b4e
  merkle root  919704153c67d1564a7f812cbc419b94b616f63d034ba2528a35aae2b2e7b65d
  block time   1797394116 = 2026-12-16T04:08:36Z

height 980392
  block hash   000000000000000000011a8144a22a13dd01cb7f0cec596fb9fd4c77f2787832
  merkle root  83e6aecc6d3b1402e91d0fe4ee7ec9a23719dac1c4207150f909a1c4fa3f6437
  block time   1797414365 = 2026-12-16T09:46:05Z
```

## Comparison

```text
980362  root  MATCH Claude (50520e2c...49cd7ee5) ; hash MATCH GPT (ends 38cd9a) ; both explorers
980364  root  MATCH Claude (91970415...b2e7b65d) ; hash MATCH GPT (ends 4669b4e) ; both explorers
980392  root  MATCH Claude (83e6aecc...fa3f6437) ; hash MATCH GPT (ends 2787832) ; both explorers
```

Claude's offline computation of one distinct root per height, GPT's 21/21 MATCH, and
this lookup from two independent explorers now agree on all three heights: same merkle
root, same block hash, same block time. V2 closes as MATCH 3/3 heights, cross-checked
on two explorers.

## What this proves, plainly

The Bitcoin attestations anchor the seven sealed records at the block times above, all
on 2026-12-16 (03:57Z, 04:08Z, 09:46Z). They prove the record files' sha256 values
existed no later than those block times. They do not prove the records existed on their
own seal dates (2026-12-07, 2026-12-08, 2026-12-13): the stamps were made ~03:49Z on
2026-12-16, after D2 (owner's yes 2026-12-16 03:02:59Z), so no date earlier than
2026-12-16 is anchored.

Seal states on 2026-12-16 (dispatch/seals/STAMPS.md), and what the anchor carries for
each:

```text
already opened before the anchor:
  2026-12-07_WO-X15.json       opened
  2026-12-08_WO-COOP.json      opened
  2026-12-08_WO-CORR.json      opened
  2026-12-08_WO-SHAPE.json     opened
  2026-12-08_WO-STANDIN.json   opened
  For these five, the stamp was made after opening, so the Bitcoin anchor proves only
  that the records did not change between stamping (~03:49Z) and the block times. It
  does not anchor their sealed answers' existence at their seal dates.

not opened:
  2026-12-13_WO-FORM1.json     plaintext not posted
  Simulators forest-model-ledger/holdout/holdout_commitment.json   sealed, Phase B not started
  For these two, the anchor carries full strength: the sealed records existed, unchanged,
  by the 2026-12-16 block times.
```

So the correct reading of WO-OTSUPGRADE1's upgraded proofs: every seal record is
anchored to 2026-12-16 block times; for the five seals already opened by then, that is
a no-change-since-stamping proof, not an existence-at-seal-date proof; for FORM1 and
the holdout commitment, still sealed, it is an existence proof at the block times, and
any later opening can be checked against this anchor.

V2 done. V3 (replacing seals) not done here. This return is a draft PR, not merged;
the owner decides the merge.
