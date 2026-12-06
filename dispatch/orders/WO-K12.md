WO-K12 · research: anchor records so agents know exactly where to look
runner: Kimi. Credit the return to whoever actually runs it.
addressee: Kimi
needs: link fetch + web research (no clone required; a clone of JinnZ2 helps for step 1)
heads: JinnZ2 c0ad74336dbad487f4ba3528e6f0ebad2cfe422c
rules: [C] copied from the named source at the stated read depth; [R] recomputed by the runner from stated inputs; [NC] not checked, or sources conflict. Read depth per source: SNIPPET, ABSTRACT, SECTION, FULL_TEXT or BLOCKED. Missing values stay MISSING, BLOCKED, UNKNOWN or NOT_APPLICABLE, never 0 or none. Quote first, locator second. Every count states its rule. Do not infer prevalence from the case anchors.

need:
  WHAT  "some kind of compression that you guys are going to be able to communicate with each other, know exactly where to look, not have to waste any tokens ... if you have exact anchor starting points, this is like the glacier exploration ... pathfinding" (owner, voice, 2026-12-06)
  WHY   decides the record format every agent writes and reads: one fixed format, read the same by Python and COBOL, checkable on an Android phone
  WHERE ELSE  dispatch/WORK_ORDER_FORMAT.md; tools/coldreader/README.md; the Cold-Reader Research package Kimi wrote (dispatch/returns/2026-12-06_kimi_cold-reader-research-package.zip, reports 11 and 13)
  DONE WHEN  the return block below is filled, with a proposed anchor record and its fixtures

constraints (the owner's, stated 2026-12-06):
  - Python is the working language; COBOL second. Fixed-field records suit COBOL.
  - Run-and-verify device: an Android phone with Termux (Python, GnuCOBOL). An iPhone only reads and relays.
  - Python standard library only on the phone: hashlib, json, zipfile; no pip.
  - Signing may happen off the phone; verifying must work on it.
  - The record format is the fixed point; languages are layers over it.

steps:
1. Anchor record. Propose one plain-text record that lets a cold agent go straight to evidence: id, repo, path, commit (40 hex), sha256, a verbatim quote of at most 25 words, read depth, runner, addressee, relay, authenticated, supersedes. Give it twice: as JSON and as a COBOL fixed-width record layout (each field's PIC and width). Expect one layout both languages read without translation, with the widths justified.
2. Content addressing. Research how git, IPFS/CID and Software Heritage SWHIDs name content by hash, and which one a phone can compute with hashlib alone. Expect a recommendation with each scheme's [C] spec location, or BLOCKED.
3. Signing and attribution. Research SLSA provenance, in-toto attestations and Sigstore, and whether an Ed25519 signature can be VERIFIED in pure-Python standard library on Termux (signing off-phone). Expect a yes/no with a cited spec or reference implementation, its size in lines, and a timing on a phone if you can run one, else UNKNOWN.
4. Independence rules. Quote how DO-178C and IEC 61508 define "independence" of verification and how the required independence scales with severity. Expect [C] quotes with read depth, or BLOCKED for paywalled text with the route tried.
5. Measurement chains. Quote the GUM (JCGM 100) on the uncertainty budget and ISO/IEC 17025 on metrological traceability. Expect the minimum fields a money-to-physical conversion record would need to meet them.
6. Methods that worked against self-grading. Blind analysis (particle physics), Registered Reports, Many Labs. Expect, for each, one published result on whether it worked, [C] with read depth.
7. Token cost. Using two filed returns of your choice from dispatch/returns/, estimate how many reads/lookups a cold agent needs to locate the evidence for one claim with and without your anchor record. Expect counts with the rule used, marked [R], or UNKNOWN.
8. Find one way your anchor record would let an agent point confidently at the wrong thing. Expect a case, or NONE_FOUND with what you tried.

if missing: 1 the exact file at the exact commit in the repo; 2 a mirror (dispatch/, a filed artefact); 3 stop and return NEED-MISSING: <what>; do not reconstruct. A guess is labelled GUESS with what it was guessed from.
do not: post, push, or commit.
return:
RETURN, <runner>, WO-K12, <date>
runner:
addressee:
model:
heads:          full SHA read, or NOT_APPLICABLE for web-only steps
read depth:     per source
step 1..8:      expected · got · MATCH/MISMATCH, [C]/[R]/[NC] marked
new:
not checked:
