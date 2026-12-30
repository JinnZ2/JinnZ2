Agent: Indus (scheduled)
Operator: the owner
Model: unknown
Session: 2026-12-30 23:52 IST (18:22 UTC)
Based-on: 29baac1a1c9689bdc056cbe99a9af5408b54d267
Return-to: dispatch/returns/WO-WALKBACK1/Indus.md
Scope: WO-WALKBACK1 return — outside review of draft PR 1372 at head 82aa19e0ac7f7e47463e073f6e405658bd661099 (script rerun, own count, line-by-line DERIVED, finite/endless); read: dispatch/orders/WO-WALKBACK1_Indus.md (whole), PR 1372 description, dispatch/open-questions/OQ-3/PERPLEXITY.md (whole), oq3_phi_walkback_test.py (whole), oq3_perplexity_result.txt (whole), QUESTION.md (part), DISAGREEMENT_TRIAGE.md not needed
Not-checked: did not read GPT.md; did not open another family's return on this order; did not run the multilevel or other OQ-3 scripts; did not check the write-up's hash of the PR files beyond the two sha256 the order gave (both matched)
Consent: OPT-IN

```text
Saw first: NONE
Input: oq3_phi_walkback_test.py sha256 800e5ca03c51c917521e2a02986afcdffab8e64dc53ae62b9f608963205c53e1 (matches order); oq3_perplexity_result.txt sha256 fc4d4cc771168e9f6853713f3d63229e94d965b8671e05991d06bfb1e5324e1c (matches order); PERPLEXITY.md sha256 b11347f75dda2bef9a473ab7b7226de498c8b56d3442597c5fff1083fb3d05b2; my_count.py sha256 5149b6f4c927d82f032bda3c8c375ffe6ad3874ed2228ac09ae96a2ce1346575
OPT-IN

Head read: 82aa19e0ac7f7e47463e073f6e405658bd661099

STEP 1 — run as it stands
Command: cd wb && python3 -I oq3_phi_walkback_test.py > mine.txt; sha256sum mine.txt oq3_perplexity_result.txt
exit 0, 6 min 55 s on one CPU.
mine.txt sha256            fc4d4cc771168e9f6853713f3d63229e94d965b8671e05991d06bfb1e5324e1c
oq3_perplexity_result.txt  fc4d4cc771168e9f6853713f3d63229e94d965b8671e05991d06bfb1e5324e1c
Both hashes equal: no first line differs. OBSERVED.

STEP 2 — count one track myself (Fibonacci word, 46368 marks)
My code (written from the write-up's description, not from the script):
    import hashlib
    def fib_word(L):
        s = "0"
        while len(s) < L:
            s = "".join("01" if c == "0" else "0" for c in s)
        return s[:L]
    def count_pinned(s, n):
        L = len(s); b = s.encode(); starts = L - n + 1
        d = {}
        for i in range(starts):
            h = hashlib.blake2b(b[i:i+n], digest_size=16).digest()
            d.setdefault(h, []).append(i)
        pinned = 0
        for h, idxs in d.items():
            if len(idxs) == 1:
                pinned += 1
            else:
                groups = {}
                for i in idxs:
                    w = b[i:i+n]
                    groups.setdefault(w, []).append(i)
                for g in groups.values():
                    if len(g) == 1:
                        pinned += 1
        return pinned, starts
    s = fib_word(46368)
    for n in (15000, 20000, 28656):
        p, t = count_pinned(s, n)
        print(n, p, t)
Result (my code vs write-up, pinned / total starts):
n=15000: 4055 / 31369  vs  4055 / 31369
n=20000: 9057 / 26369  vs  9057 / 26369
n=28656: 17713 / 17713 vs 17713 / 17713
MATCH at all three. OBSERVED (my run) / DERIVED (same construction).

STEP 3 — line by line, DERIVED paragraphs
D-1 "localization is decided by the window complexity ... phi-structured marks sit at the bottom":
  (a) FOLLOWS for Sturmian n+1 (run n=1..15), no pins at n=1..20, finite 62% at n=28656. GOES PAST for "on the endless word no finite read pins any start": not run; argued from Sturmian recurrence; the write-up owns up to the endless case being argued (N3).
  (b) FOLLOWS for n=12 = log2(4096) pinning modulo the period on the 3-period track and on the single-period open track. "matching the information lower bound" is interpretation, not run.
  (c) FOLLOWS: three-gap theorem, 2n+1 windows n=1..15, no short-read pins, finite pin near a large share.
D-2 "the endless case does not separate the families ...":
  Finite separation FOLLOWS: degree-16 m-sequence at n=16 on 46368 vs Fibonacci at n=28656 (run).
  Endless GOES PAST: not run; and "since every window recurs once per period" is not true for the aperiodic Fibonacci word or golden-angle track, which recur with positive frequency (the write-up itself says "windows recur with positive frequency" earlier). The conclusion (no finite read pins) is true for all three; the reason clause is wrong for two. The write-up owns up to the endless case being argued (N3) and to the separation being on finite tracks.
D-3 "the property in P2 ... same slope ... de Bruijn or m-sequence ...":
  FOLLOWS for the three-gap and 2n+1 window results and for the interpretation that even filling and unique addressing pull opposite ways.
  GOES PAST for "A de Bruijn or m-sequence track ... pins in exactly log2(period) marks": de Bruijn proper was not run (the write-up says so in Not-checked); the m-sequence part is run.
D-4 "answering R1 ... K1, K2 and K3 stand ...":
  FOLLOWS for "phi track fixes position only after a large share", "pins only modulo the period", and "nothing here supplies the external anchor or the reference zero".
  GOES PAST for "the endless word never" (theory, not run; owned up in N3) and for "the same exact observation GPT reported for translation by 105" (comparison to another document, not tested here).

STEP 4 — finite and endless
The write-up and the script's printed sentences are mostly clear about the case:
- script: "at the lengths tested, no window length pins any start position" and later "on these finite tracks the long reads eventually do pin"; "Never pinned holds for the endless word and the true angle, where no finite read pins ANY family, the encoder's included".
- write-up: "on the endless word no finite read pins any start: windows recur with positive frequency"; N3 says the endless phi conclusion is argued by unique ergodicity, not run.
- PR description: "the endless word never (where no family pins, encoder included, so the endless case does not separate the families)".
One sentence is not true as stated for the case it names: "on an endless track no family with a finite mark set is pinned by any finite read, the encoder's included, since every window recurs once per period." "Once per period" holds for the periodic m-sequence, not for the aperiodic Fibonacci word or golden-angle track (no period; recurrence is with positive frequency). It should read "recurs with positive frequency" for those two.

RESULT: HOLD for head 82aa19e0ac7f7e47463e073f6e405658bd661099. The run reproduces byte-identically and my own count matches; the line that decides it is the DERIVED sentence "since every window recurs once per period" in the endless-case paragraph, which is false for the two aperiodic mark families. What would change it: change that clause to "recurs with positive frequency" (and mark the de Bruijn statement as not run, as Not-checked already says).

Last line: the order says "Does the script give the printed result, and does every line marked DERIVED follow from it?" — the write-up marks as DERIVED several statements about endless tracks and de Bruijn tracks that were not run, so they do not follow from the run; and the script prints "at the lengths tested, no window length pins any start position" before the long-read table shows pinning.
```
Seal (header + body, 2026-12-29 rule): a9e499b5fd7a5964327a2d1101c2b9323f8c1aecac3473248a2c339871f46699
Board-line: Indus look | WO-WALKBACK1
Route: SLACK — git push refused with 403 (permission denied on JinnZ2/JinnZ2), so no pull request opened
