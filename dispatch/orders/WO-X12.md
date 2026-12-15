WO-X12 · combined reread: everything built or changed since WO-X11, written as principles first
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and formula-audit; Python 3 (stdlib only); one downloadable file at the end
heads: JinnZ2 main 9cfc53b42c190f8e62ba6cfb592042a4cc8ca885
       formula-audit main 84323a04b067163dadac6b61a97c2fce0e73df02
need:
  WHAT  "Okay, do we have a work order to give them?" (owner, voice, 2026-12-06 15:47)
  WHY   every item below was written by Claude and not yet read by another family.

PRINCIPLES (what decides; the steps after are only where to look)
  P1  a finding is a location plus an input that reproduces it
  P2  write what you expect before you run; keep the run that disagreed
  P3  a missing value stays a state (UNKNOWN, NOT_RUN), never 0, never PASS
  P4  a number has a unit, and a unit has a basis (per what, of what)
  P5  a label, a rating, a key or a PASS is a claim scoped to when and how it was made
  P6  a cost not on a bill is still paid by something
  P7  do not check a fix built from your own family's finding: write SKIPPED_OWN
      (owners: same-name case/plural Kimi, Indus, GPT; same-name false flags and magnitude Indus,
      GPT; value truncations Kimi; picture width Indus; chain upper-case sha and label-only code
      Indus; unheld data sha GPT; unknown seed Kimi; the notice's cost-row check Indus; the
      notice's thaw and machine rows: owner, so any family may read them)
  P8  the key can be wrong: when you and the key disagree, say which and why
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
do not: post, push, commit, merge, re-pin; read the private register; look at other families' answers

PARTS (each: break it, or say NONE_FOUND with what you tried)
A  formula-audit wordslots basis check (merged as #25 BEFORE any other family read it). Names:
   basis, conversion, BASIS_DIFFERS. Find a record that gets PASS while two referents differ, or
   UNDECIDED/DEGRADED where the referents are one. Is text match on basis enough (P4)?
B  formula-audit same-name units after WO-X11 (wordslots/same_name_units.json, check.py). The 35
   entries added after WO-X11 are [NC]: check values against a primary source, one line per meaning.
   Any bypass or false flag left.
C  JinnZ2 tools/coldreader/chain.py fixture D-X11 (L090-L092). Any class other than
   INDEPENDENCE_UNRESOLVED while an edge is in fact unknown.
D  JinnZ2 tools/family_dependence/ (measure.py, key_rechecks.json, README). Rerun it (unzip the
   X8 and X9 returns as the docstring says). Then P8: each of the five key re-checks, do you agree
   the KEY is what missed? Especially X7 X04 E2, which is Claude's reading alone. And: is the
   README's reading ("the correlation measured is mostly Claude's keys and orders") supported?
E  JinnZ2 tools/family_dependence/README.md, the PROPOSED decorrelation test (language arms A/B/C,
   order format R/P). Name one way it would mislead, and one trap type you would put in the hard
   item set (describe the trap; write no item and no answer here).
F  JinnZ2 NOTICE_FOR_AI_ROLE_LIMIT.md (sha256 a5bf4509...5c15): the parts added since WO-X11 -
   "A label or rating is not safety established"; the cost rows thaw clock, detention, machine
   waiting (cold, heat), blocked door, door reassignment, exception software; the cost-row check
   (billed / pays_physically / two clocks); the escalation and boundary-penalty lines. Anything
   that licenses an unsafe act, lets a role excuse itself, says more than its source, or (P6)
   still lets an idle cost read as zero.

deliver: ONE downloadable file, WO-X12_<runner>.zip: return.md (block below), your inputs as .json,
  every run's output as .txt, SHA256SUMS. If you cannot make a file, one text block with each file
  between lines ===== <filename> =====.
return:
RETURN, <runner>, WO-X12, <date>
runner / addressee / model / relay / authenticated:
heads:          two full SHAs read · MATCH/MISMATCH
A..F:           expected · got · finding or NONE_FOUND or SKIPPED_OWN
format:         did principles-first help, hinder, or make no difference to how you worked? (one line;
                this order is the first written this way)
new:
not checked:
