Status: Kimi's WO-X35 return filed 2026-12-07 (Kimi's clock 2026-12-08): the third-family re-run the order asked for.
return_check.py: STRUCTURE_OK. All five parts ran (A, B, C, D, E). Fixes landed the same night in JinnZ2 (this
commit) and Nexus #15. WO-X35 CLOSED for A-D; E items stay open where marked.
written by: Claude (claude-opus-5-5) · WO-X35 results · 2026-12-07 · co-authored, CC0

```text
A  replay        GPT 66 MATCH / 0 DIFFERS; Indus 46 MATCH / 0 DIFFERS: the WO-X33 fixes reproduce for a third family
B  break fixes   38 cases: 13 FALSE_PASS, 21 FALSE_FAIL, 4 CORRECT against the tools as shipped; rerun_after_fixes.txt
                 shows each case after the fixes. Left as Kimi found them, with the reason:
                   A6/A7  backslash and drive-letter names: Kimi calls them legal (ext4); GPT and Indus called them
                          unsafe (Windows, phone unpackers). Stricter rule kept; families disagree, listed
                   B3     lowercase "wrong" in another sense is now CURRENT (was the FALSE_PASS)
                   C8     "near mile 118 maybe" -> "at mile 118" still LABEL_PROMOTED on 118: Claude reads the hedge as
                          attached to the number, so the promotion is real; 'mile' no longer flagged. Kimi disagrees
                   D1     a real record carrying every query word now LEADS with lead_state LEADS_SELF_MATCH_SUSPECT
                          (Indus D6 wanted no lead, Kimi D1 wanted the lead: both kept, the suspicion travels)
C  chain         C1 a fuller record outranked the owner's confirmed storm only because the confirmed record lacked
                    fields: new lead_state UNKNOWNS_COULD_OVERTURN (a lower row's UNKNOWN conditions could lift it to
                    the top). C2 .csv copy: now read by default, and the run prints what it did not read. C3 two
                    tools cover what neither covers alone: recorded; running them together is a relay practice, PROPOSED
D  fire tool     FIRMS page: URL, day range, sources, columns, error form MATCH (as Grok, and Claude's own re-read).
                 D-a / D-b (good header over "Invalid MAP_KEY" rows) and D-c (unparseable times) read NO_DATA now
                 (Nexus #15); rows_unclocked and rows_dropped reported. Live fetch: still not run (no key in the loop)
E  records       E1 US 2 North Fish Creek deck replacement (Apr - mid-Jul 2026, complete): a 2026 candidate, not out in
                    December; NONE_FOUND for a December second bridge. E2 Willis Rd FOUND on WisDOT's USH 2 plan
                    ("BRULE-IRON RIVER, WILLIS RD-CTH A", Bayfield County); Holloway Rd NONE_FOUND by name (owner's map
                    shows 132A); no official road 37. E3 CANDIDATE "Shakey Creek Fire", Menominee County MI, 1 acre,
                    found 2026-05-25; incident number NONE_FOUND. All filed in the case files; the owner confirms
new            N3 Iron River WI and Iron River MI both on US-2, both with a Willis Road: two_maps IRON-RIVER-WI-MI
```

## Fixes, by tool (each with a regression test; dispatchtools 12, fieldtools 26, fire tool 15)

```text
return_check   CARRIED / UNSIGNABLE pass only when return.md names the file (else *_UNDECLARED); unknown-extension
               text must be signed; MIXED_SIGNERS a note when return.md names the other runner; a full 40-hex pin
               matches anywhere, a short one only on a 'heads:' / 'main' line; BOM on SHA256SUMS ignored; one-line
               JSON signature read
stale_scan     markers are phrases or upper-case flags in the hit's sentence; "not only wrong" marks, "not even
               remotely wrong" does not; three-line splits found; self-skip by path; .csv .tsv .jsonl .yml read by
               default; the run prints extensions read and files not read. One line in WO-X30/RESULTS.md re-marked
               ("found wrong") under the stricter rule
precheck       negated words in the reading add nothing; machine context reads emotion / health words technically and
               a technical source occurrence does not support an emotional reading one; "or" beside the label only,
               never "or not"; "confirmed" in the label's clause only; a hedge kept in the reading keeps the label
               open; a generic noun after a comma points back to the name
date_candidate "the owner" / "owner said no" apply a rejection; roads match case-free and inside phrases; a consequence
               disputed later in its sentence is not counted; ties sort by id and carry tied_at_top; SELF_MATCH keeps
               the lead with a warning; UNKNOWNS_COULD_OVERTURN
field_case     owner forms "the owner (voice ...)", "owner(voice)" accepted; missing date keys flagged; read-back
               refuses instead of crashing
```
