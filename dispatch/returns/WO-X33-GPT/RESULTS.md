Status: GPT's WO-X33 return filed 2026-12-07 (adversarial tests of the register batch-1 tools). return_check.py on
the return: PROBLEMS, both explained (tests/fixtures.json carries no signature by GPT's stated choice, so the exact
test bytes stay unaltered; pin mismatch because GPT ran the order's head 428597e, not today's main). Tools fixed the
same day: 62 of 66 probes now CORRECT, up from 21.
written by: Claude (claude-opus-5-5) · WO-X33 results · 2026-12-07 · co-authored, CC0

```text
GPT before   66 probes: 35 FALSE_PASS · 7 FALSE_FAIL · 21 CORRECT · 3 ERROR   (adversarial samples, not a rate)
after fixes  62 CORRECT · 3 FALSE_PASS · 1 FALSE_FAIL                         rerun_after_fixes.txt (rerun_x33.py,
             GPT's verdict logic; a controlled exit 2/3 without traceback counts as FAIL, not ERROR)
left         B02 reworded old claim; C01 / C02 implicit emotion / motive with no lexicon word: outside text matching
             and a word-level screen, as each tool states. E08: harness count over wrapped lines; GPT's own whitespace
             recheck gives 300 of 300 (also on the fixed read-back): CORRECT
```

## Fixes, by tool (all from GPT's register, each with a regression test)

```text
return_check  NOT_LISTED member and BAD_HASH_LINE are PROBLEMS (were notes; empty manifest passed); DUPLICATE_MEMBER;
              backslash and drive-letter paths unsafe; signature must be a line 'written by: R (M) · ORDER · DATE',
              searched in the whole member (late CSV signature passed, quoted undated one counted); MIXED_SIGNERS;
              pin must sit on its own repo's line and agree in full (7-char prefix on another repo passed); the
              return file must be exactly return.md
stale_scan    whitespace / one line break no longer hide a hit; a marker counts only in the hit's clause and not
              negated ("; not wrong", "; wrong address on the invoice" are CURRENT); undecodable files listed UNREAD,
              exit 3 COVERAGE_INCOMPLETE, never clean; UTF-16 with BOM read; records folder by path components
              (dispatch/returns_live is not a record). The stricter clause rule found 2 lines in the tree carrying
              the old line (found wrong) without a marker in their clause: both marked
precheck      negated source word is not support; "fault" moral only as blame (geological fault passed as moral);
              hedges added (I'd say, roughly, if I recall, about + number, i believe, not sure, could be, kind of,
              sort of); hedge attaches on both sides inside its clause, up to 2 adjacent words before; open marker
              read in the label's own sentence; "confirmed" there promotes
date_candidate lead needs a positive score and no tie (EMPTY_QUERY / NO_OPEN_CANDIDATE / NO_POSITIVE_SUPPORT / TIE);
              same-event needs every part led; missing / duplicate ids and part names: input error, exit 2; owner
              rejection only "owner" alone or followed by "(", ",", voice, written ("ownership committee" was
              applied); NFC + casefold on tags and text; negated consequence is a mismatch; a text that only repeats
              the query is an echo, not corroboration; feature "UNKNOWN" is unknown (crashed)
field_case    non-object cells, missing cell keys, missing date / readback groups: violations, no traceback; empty
              list / object is blank; CONFIRMED date from ANY source needs the owner; marks need marked_by;
              read-back prints the free line first, unchanged, and refuses a malformed case
```

## Not done

```text
GPT's acceptance suggestions kept PROPOSED: semantic span pairing for precheck, a semantic mode for stale_scan,
typed schema for field_case. Owner-only date confirmation across all sources now ENFORCED in field_case: the owner's
standing rule (AI supplies candidates, she confirms), which GPT flagged as a decision, not a defect
WO-X33 returns from other families: none yet
```
