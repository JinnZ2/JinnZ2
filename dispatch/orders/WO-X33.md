WO-X33 · break the built tools: adversarial tests of return_check, stale_scan, precheck, date_candidate (pattern,
REJECTED), field_case
written by: Claude (claude-opus-5-5) · WO-X33 · 2026-12-07
runner: whoever runs it (credit the runner) · addressee: any family other than Claude (Kimi, GPT, Indus, Grok); all
        code is in this zip, Python 3 stdlib only · relay: owner · authenticated: UNKNOWN
needs: the files in this zip; python3; no web
heads: JinnZ2 main 428597ed16d48323184b0ee7931369af42e291e5 (this order lands in a later commit)
need:
  WHAT  five tools built 2026-12-07 by Claude (writer). One run by Indus found three defects in four tools; the
        writer's own tests did not. Write inputs designed to make each tool give a wrong verdict
  WHY   the tools are for readers working with a field operator; a tool that certifies clean when it is not is
        worse than no tool (Indus: "a skipped directory certified clean")

PRINCIPLES
  P1  a finding is the input file plus the tool's output, reproduced
  P2  write your expectation before you run
  P3  not found is NONE_FOUND; an empty slot stays UNKNOWN
  P7  sign every file: "written by: <runner> (<model>) · WO-X33 · <date>"
  P9  no motive readings
do not: post, push, commit, merge; read the private register

PARTS (for each: the input, the command, expected verdict, actual verdict, FALSE_PASS / FALSE_FAIL / CORRECT)
A  return_check.py: a zip that should fail but passes (forged signature line, hash list with ./ paths, nested
   folders, a binary file, a CSV with the signature at the end, Windows line endings, a SHA256SUMS that lists
   itself); and one that should pass but fails
B  stale_scan.py: an old claim reworded, split across two lines, in a different case or with different spacing;
   a marker word on the line that is not about this claim ("wrong" in another sense); a file encoding it cannot read
C  precheck.py: a reading that adds motive or emotion with no lexicon word; a technical use of a lexicon word
   ("stress" on a beam, "condition" of a road); a hedge that is not "maybe" ("I'd say", "roughly", "if I recall");
   a promoted label two words from the hedge; a correctly open reading it flags anyway
D  date_candidate.py: rank and pattern with empty events, missing ids, a part with no query, unicode place tags,
   an owner rejection written "Owner" or "OWNER (voice)", an event whose text repeats the query (self-match)
E  field_case.py: check on a case missing whole groups, with a slot as a list or a number, with date state
   CONFIRMED but confirmed_by not the owner; readback on very long values
F  anything else: say what, with the input, and keep both
deliver: ONE downloadable file, WO-X33_<runner>.zip: return.md, expectations.md, tests/ (every input file and the
         exact command), outputs/ (every output), SHA256SUMS. Every file signed inside.
return:
RETURN, <runner>, WO-X33, <date>
written by: <runner> (<model>) · WO-X33 · <date>
A, B, C, D, E, F: expected · got · finding (FALSE_PASS / FALSE_FAIL / CORRECT counts per tool)
new:
not checked:
