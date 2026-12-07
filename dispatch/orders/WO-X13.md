WO-X13 · governance: read the trade-bottleneck map, fill its void slots, and pilot a stance-drift comparison
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2/Mathematic-economics; web access for parts B and C; Python 3 stdlib if you compute; one downloadable file at the end
heads: Mathematic-economics branch claude/governance-physics-trade-flow 4dd581071593f03b7e7bac00d6c25e29b00dd103 (PR #53)
       JinnZ2 main 4c2ffca5992121384839b7b402cce766d2ab560f
need:
  WHAT  owner, voice 2026-12-07: "should we give us uh, order for uh, other models to look at the governance?"
        and: "taking viewpoints of people in similar positions ... find the similarities, find where they differ ...
        is it a semantic drift? Is it something that benefits them where they drift?"
        and: "give it to a China model. Uh, have it think in Chinese"
  WHY   PR #53 was written by Claude and no other family has read it. The comparison tool does not exist yet.

PRINCIPLES (what decides)
  P1  a finding is a location plus an input that reproduces it
  P2  write what you expect before you look; keep what disagreed
  P3  a missing value stays a state (UNKNOWN, NOT_RUN), never 0, never "none"
  P4  same scale both ways: every country, every person, every field; a caveat applied to one side is applied to all
  P5  a term has a definition; the same word on two sides is checked for two meanings before it is compared
  P6  a stake is a recorded fact (affiliation, funder, disclosed holding), never a reading of motive
  P7  no verdict on any country, party or person; report found / scope / unresolved
  P8  the map can be wrong: when you and it disagree, say which and why
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
do not: post, push, commit, merge; read the private register; look at other families' answers;
        collect anything about a person that they or a public filing have not published

PARTS (each: break it, or NONE_FOUND with what you tried)
A  governance_physics/trade_flow/ (README.md, nodes.json). For each node: does the source say what the node says?
   Is any node held to a different scale than another (P4)? Is any loop or fix in the README stated past its sources?
B  fill the void slots, each with source, locator and read depth; what you cannot find stays UNKNOWN:
   EU (DG Trade, trade defence, anti-coercion instrument); at least three of the 60 Section 301 partners' trade
   ministries; current Commerce 232 exclusion backlog (the map's latest count is 2021); MOFCOM licence counts;
   USTR statutory clocks; US Trade Promotion Authority status (the map carries "lapsed 2021" unchecked).
   Add physical series if found: port dwell days, customs clearance days, on both sides.
C  stance-drift pilot: Michael Pettis and Jeffrey Sachs on China trade ("overcapacity", tariffs, chip controls).
   Per claim, one row:
     person · quote · locator · date · term · definition used (as written, or UNKNOWN) · data cited ·
     frame as written (ZERO_SUM / PARTIAL / POSITIVE_SUM / UNDECLARED) · datable prediction (or none) ·
     outcome if resolvable (or UNRESOLVED) · stake: affiliations, funders, disclosed holdings from public
     sources only (or UNKNOWN; never inferred)
   Then, where they agree and where they differ; each difference classed as DEFINITION / DATA / SCOPE / TIME /
   ALIGNS_WITH_STAKE / UNEXPLAINED. ALIGNS_WITH_STAKE records that a difference lies in the direction of a
   recorded stake; it does not say the stake caused it.
   Track record: each person's datable past calls and what happened, with sources. Count rule stated.
D  language arm (a family that works best in Chinese; Kimi first): read Chinese-language sources on the same
   terms (e.g. 产能过剩 "overcapacity", and the Chinese renderings of Pettis's and Sachs's pieces). Work in Chinese,
   answer in English. Record every term whose Chinese meaning differs from the English one (P5), and any claim
   that reads differently in the Chinese rendering. A family whose best language is English writes ARM_D_SAME.
E  name one way part C's tool would mislead, and one guard against it.

deliver: ONE downloadable file, WO-X13_<runner>.zip: return.md (block below), tables as .json, SHA256SUMS.
  If you cannot make a file, one text block with each file between lines ===== <filename> =====.
return:
RETURN, <runner>, WO-X13, <date>
runner / addressee / model / relay / authenticated:
heads:          SHAs read · MATCH/MISMATCH
A..E:           expected · got · finding or NONE_FOUND
new:
not checked:
