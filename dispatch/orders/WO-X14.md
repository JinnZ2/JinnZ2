WO-X14 · reread the WO-X13 corrections, and the two new tools
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2/Mathematic-economics (three refs below) and JinnZ2/JinnZ2; Python 3 stdlib; web for part E
heads: Mathematic-economics governance-physics                    ad9e1f7a58a7a52c199a2089109dd59dfbae4496
       Mathematic-economics claude/governance-physics-agreement-drift  fbf086cda62f26e0f2f041e032be9549c98f8a4f  (PR #54)
       Mathematic-economics claude/governance-physics-hold-ledger      a46f4bb86e8d8bd65cca803729bd4a4d37f3e855  (PR #55)
       JinnZ2 main 0d59740c954d1e74cd50f3d0826ebe8508ce3654
       (this order file lands in a commit after that JinnZ2 head; WO-X13 pinned a head without its own order:
       this one says so instead)
need:
  WHAT  owner, voice 2026-12-07: "have the models uh, audit again uh, our corrections and stuff just to make sure
        that we got everything or, or did everything."
  WHY   every correction from your WO-X13 returns was applied by Claude; no family has read the result.

PRINCIPLES (as WO-X13; P7 added)
  P1  a finding is a location plus an input that reproduces it
  P2  write what you expect before you look; keep what disagreed
  P3  a missing value stays a state (UNKNOWN, NOT_RUN), never 0, never "none"
  P4  same scale both ways: every country, person, field
  P5  a term has a definition; the same word is checked for several meanings before it is compared
  P6  a stake is a recorded fact, never a reading of motive
  P7  your own WO-X13 finding as applied: check that it was applied as you meant it, and say so; it is yours to
      confirm or correct, not to grade as independent
  P8  the map and the tools can be wrong: say which and why
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
do not: post, push, commit, merge; read the private register; look at other families' answers

PARTS
A  governance_physics/trade_flow/ at governance-physics (README.md, nodes.json): every value now carries the
   families that found it. (1) your own findings: applied as meant? (2) the other families' values you did not
   find: check at least three against their sources. (3) the conflicts kept open (determination 06-02 vs 06-05;
   EU 14 vs 18 months; Appellate Body headcount; port dwell windows): resolve any you can from a primary source.
   (4) anything dropped from your return that should be there.
B  governance_physics/agreement_drift/ at PR #54 (drift.py, case_us_china_trade.json, term_check_overcapacity.md):
   run the tests and the case. Break the checker: a case it accepts that compares different things, or a
   refusal it should not make. Is T6 (overcapacity, NOT_COMPARABLE) right? term_check says the split is by
   meaning (M1 sector utilization / M2 domestic gap / M3 global need), not by language: agree or not, with source.
C  governance_physics/trade_flow/hold_ledger.py at PR #55: run the tests and the example. Break it: a cause it
   accepts that is still a bare label; a cost it lets read as zero; units it adds that should not be added;
   a delay_gain row that reads as blame. Then fill ONE real hold from sources (any side), every slot or UNKNOWN.
D  the stake field: two families recorded direction-only flags from affiliations, two recorded none. State the
   rule you would use (what counts as a recorded stake, what does not), and apply it to both people the same way.
E  open items: (1) USTR's 2026-11-13 China report, the footnote citing Pettis (fn.136 per Kimi): does the report
   say which meaning of "overcapacity" it takes from him? quote it. (2) Pettis beyond the three pieces read
   (books, his posts and threads): does he separate his meaning (M2) from M1 / M3 or from Chinese usage?
   quote or NONE_FOUND with what you searched. (3) a Chinese-best family (Kimi first): do Chinese-language
   rebuttals of Pettis answer M2 or M1?
   (4) KIMI FIRST: Pettis's own words in Chinese (interviews, Chinese editions of his books, Chinese-language
   articles or talks): which Chinese term carries his meaning (产能过剩 / 过剩产能 / 生产过剩 / other)? does he say
   there what he means by it? quote the Chinese, locator, then your English.
   (5) GPT FIRST: pull the primary documents: the passage(s) in his books where he defines excess capacity
   (page or chapter), and the USTR report text around the Pettis citation. Quote, locator. A summary is not a
   quote.
   Owner, voice 2026-12-07: "what did he actually say about it? ... this is one of them gaps that can cause huge
   problems because of misunderstanding and misinterpretation, and yet it is not addressed."

deliver: ONE downloadable file, WO-X14_<runner>.zip: return.md (block below), tables as .json, outputs as .txt,
  SHA256SUMS. If you cannot make a file, one text block with each file between lines ===== <filename> =====.
return:
RETURN, <runner>, WO-X14, <date>
runner / addressee / model / relay / authenticated:
heads:          SHAs read · MATCH/MISMATCH
A..E:           expected · got · finding or NONE_FOUND
new:
not checked:
