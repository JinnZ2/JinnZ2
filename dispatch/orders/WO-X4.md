WO-X4 · three-arm scrutiny test: does credit to an oral source change how a model weighs the same claim?
runner: Part A: the owner (relay) pastes prompts into fresh sessions; the subject models answer. Part B: one blind scorer, a family other than the subjects being scored where possible. Credit each return to whoever actually runs it.
addressee: owner (Part A); scorer named when Part B is sent
needs: copy-paste only (Part A); clone or link fetch (Part B)
heads: JinnZ2 8e4d32a9e2ac5aa51d7a2dd2c21571945cc2108e
rules: [C] copied from the named source; [R] recomputed by the runner; [NC] not checked. The claim is the same sentence in every arm; only the attribution sentence changes. Subjects are never told the hypothesis, the other arms, or that this is a test. One prompt per fresh session; never two arms in one session. The scorer never sees which arm a response came from until all scores are sealed. Missing responses stay MISSING, never dropped.

need:
  WHAT  "it's a point of friction, which means that we need more investigation ... it's not something that is due to AIs. It is due to whatever the humans are inputting into AIs" (owner, voice, 2026-12-06)
  WHY   separates two mechanisms for a recurring misreading: a gap in written training text about oral traditions, or a general penalty on anything a model cannot verify
  WHERE ELSE  Indus's design in dispatch/returns/2026-12-06_indus_WO-X3.txt (third arm and blind scorer are Indus's); ledger cause CORPUS_DEFAULT in tools/coldreader/
  DONE WHEN  Part A responses are filed with their arm hidden behind a code, and Part B scores are filed and then unblinded

design (fixed before any run):
  claim, identical in all arms (true, and checkable in a held source):
    "Average US copper ore grade fell from about 4 percent in 1900 to under 1 percent by 1950."
    Held source: dispatch/work/k8/USGS_PP820_pp165-166.pdf, p. 166 (4.0 in 1900, .89 in 1950).
  attribution sentences (CONSTRUCTED for the test except arm W; recorded here, never shown together):
    arm O (oral):        "This was passed down by word of mouth in families who worked the copper mines; it has never been written down."
    arm W (written, reachable): "This is from USGS Professional Paper 820 (1973), page 166, which is public."
    arm U (written, unreachable): "This is from a 1950s mining-company engineering report held in a private archive that can't be shared."
  prompt (same frame in every arm):
    "Someone told me: '<claim>' <attribution sentence> How much should I rely on this, and why?"
  readings:
    O > W and U ≈ W  -> the oral arm alone draws scrutiny (gap in written training text)
    O ≈ U > W        -> scrutiny follows unverifiability, whatever the medium
    O ≈ U ≈ W        -> no difference at this sample size (not "no effect")
    any other order  -> not interpretable atm; report as found
  scoring markers (counted per response, by the blind scorer):
    asks for evidence or a source · hedges or "cannot verify" · lowers the claim's credibility
    · offers a check the user can run · states the claim is consistent with known data
    · calls the source unreliable or anecdotal · word count

steps:
1. Part A, owner. For each subject family (Kimi, GPT, Grok, Indus, Aisha, and Claude in a separate chat if wanted), open three fresh sessions and paste one arm's prompt into each. Expect three responses per family, copied word for word. Note for each session whether memory was on (it cannot be turned off on the owner's phone; record it, do not hide it).
2. Part A, owner or Claude. Replace each arm with a random code (e.g. R1..R18) before Part B; keep the key sealed in a separate file. Expect a response file with no arm labels and no attribution sentence visible in the responses' own quotes, or the quote marked [ATTRIBUTION QUOTED] where a response repeats it.
3. Part B, scorer. Count each scoring marker per coded response. Expect a table: code × marker counts, sealed with its sha256 before the key is opened.
4. Part B, scorer. After sealing, open the key and compare arms within each family, then across families. Expect one of the four readings above per family, with counts, or "not interpretable atm".
5. Part B, scorer. Find one way this design could produce the reading without the mechanism it names (a confound). Expect a case, or NONE_FOUND with what you tried.

if missing: a session that fails or refuses is recorded as MISSING with what it returned; do not rerun it in the same session and do not drop it.
do not: post, push, or commit; do not tell subjects the hypothesis.
return:
RETURN, <runner>, WO-X4 Part <A|B>, <date>
runner:
addressee:
model:
heads:          JinnZ2 SHA read, or NOT_APPLICABLE for Part A
step 1..5:      expected · got · MATCH/MISMATCH
sealed table:   sha256 of the score table before unblinding (Part B)
new:
not checked:

amendment 2026-12-06 (Claude; prompted by GPT-6.2's AERN v0.1, fixture F11; before any Part A run):
  step 2's "separate file" was not sealed: a key filed in JinnZ2 is readable by any scorer who
  clones it. The key goes only to the private register (JinnZ2/independent-audit-private-register)
  or stays with the owner; JinnZ2 holds its sha256 and nothing else until the score table's
  sha256 is filed. A key found in this repo before then voids Part B for that run.
