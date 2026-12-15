Status: TN26 prior-read gate (prior_read.py) built and tested 2026-12-14 (6 tests; run on the Karst specimen: the
November scope audit in the linked repo listing comes first), not field-used. Earlier: two tools built and tested (12 tests, stdlib unittest; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 25 of its 26
dispatchtools probes now CORRECT, Indus all 21 A-B cases but B1; the misses left are reworded old claims, outside
text matching): TN11 return verifier (return_check.py) and TN22
correction impact scanner (stale_scan.py). Run against the real WO-X27, WO-X30 and WO-X31 returns (STRUCTURE_OK) and
the JinnZ2 tree (no current stale line for the corrections tested). Not established: use by another family; both
check FORM and TEXT, not truth or meaning. PROPOSED until a second family has used them.
written by: Claude (claude-opus-5-5) · dispatchtools · 2026-12-07 · co-authored, CC0

# dispatchtools

Specs: `dispatch/TOOL_NEEDS.md` TN11 (Kimi, Indus), TN22 (GPT TN-GPT4), TN23 (GPT TN-GPT5), TN26 (owner, 2026-12-11) and TN9 (Kimi, Indus).
Python 3 stdlib, no network.

2026-12-14: TN23 order_packet.py added (12 tests, all pass; run on the real WO-LOSSYLINK1 and WO-SENSORCAL1 orders).
Not established: use by any family on a real cut-off run.

```text
return_check.py ZIP --order-id WO-X27 [--pin JinnZ2=SHA] [--order ORDER.md]
  members (refuses absolute and '..' paths) · SHA256SUMS hashed member by member (non-hash lines reported, usually
  the signature) · members not listed · every text member signed "written by: <runner> (<model>) · <order>" ·
  other-order signatures · return.md present · head SHAs it names · pins named or not · order fingerprint
  exit 0 STRUCTURE_OK / 1 PROBLEMS. Form only: STRUCTURE_OK says nothing about the content (GPT WO-X25 C)

stale_scan.py ROOT --old "superseded text" [--corrections FILE.json]
  every line still carrying the old text: MARKED (the line says it is history: SUPERSEDED, WRONG, corrected,
  withdrawn ...) or CURRENT (read it). dispatch/returns/ skipped: returns are records, never edited.
  Text match, not meaning: a reworded copy is not found

prior_read.py ROOT [ROOT ...] --source "Karst 2023" --term karst --term DOI [--near mycorrhiz] [--claim "point"]
              [--searched memory] [--found NAME=WHERE] [--unreachable "chats=why"] [--json]
  TN26 prior-read gate. Before citing a source against the owner's material, or presenting it to her: searches every
  root (JinnZ2, linked repo clones, single files) in text and in file paths; audit/repositories/*.json listings
  count, so a linked repo that is not cloned is still found by its file names. Hits ranked so the reader starts
  where the record left it: audit records (by path), owner records, filed returns, bus log, rest; newest first;
  status tags read within two lines. --claim: ON RECORD <where> / PARTIAL <where> / NEW (key-word text match in
  the files that hold the source; not meaning, and not agreement). Prints the G9 line every run.
  One line per source: PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>
  exit 0 FOUND / 1 NOT FOUND / 3 UNCHECKED / 2 usage
  Choices made where the TN26 entry left them open:
    - memory and past chats cannot be searched by a file tool; the runner declares them (--searched, --found,
      --unreachable). NOT FOUND needs both declared searched, every text file read and every root present;
      anything less is UNCHECKED ("never assume unread")
    - terms are case-insensitive substrings; --near WORD keeps a hit only with WORD within five lines or in the path
    - non-text files (pdf, images) are matched by name only, never read; an undecodable text file is UNREAD
    - TN9 hook: --json carries open_items in the ledger's split (BLOCKED for a part not searched, NONE_FOUND after a
      full search). When the TN9 ledger lands, pass its file as a ROOT so open items are searched too
  Standalone network/phone companion (kept outside dispatchtools/ to preserve no-network): tools/prior_read_github.py
    (Perplexity Computer, Gemini 4 Carbon, self-report, 2026-12-14; 6 mocked-HTTP unittest tests in
    tools/test_prior_read_github.py) adds GitHub Code Search across JinnZ2 repos, zero-token public fallback for iPhone
    Python Code Pad (marks absent sources UNCHECKED on /search/code HTTP 401/403), and .zip scanning in dispatch/returns/.
```

order_packet.py  TN23 interruption-safe order packet: a run that may be cut off leaves a checkpoint the next run,
                 any family, resumes from. The bus is the memory, not the chat history.
  init ORDER.md --agent A --model M [--ids S,T] [--step ID=text] [--head NAME=SHA] [--out CP.json]
      order id, order fingerprint (sha256), pinned heads, steps (read after 'steps:'; --ids for orders without that
      block) and the order's 'do not:' operations -> CP.json, signed in "_signature". No id or no steps: refused
  mark CP.json STEP --state DONE|PARTIAL|BLOCKED|NOT_RUN|PENDING --agent A --model M
      [--evidence ...] [--output PATH] [--input PATH] [--exit N] [--op push --allowed-by "order quote"]
      [--attempt ... --holder ... --fallback ...] [--root DIR]
      DONE needs evidence; a named file must exist (hashed); BLOCKED needs the attempt; an op the order forbids is
      refused unless the order's own exception is quoted. Atomic write; the previous file kept as CP.json.prev
  resume CP.json [--order ORDER.md] [--head NAME=SHA | --repo NAME=PATH] [--root DIR]
      pending steps ONLY: RETEST (order changed, head moved, an input or output changed or missing), PARTIAL (never
      success), BLOCKED (attempt, holder, fallback: no blind retry), NOT_RUN, PENDING. DONE steps listed once as
      CARRIED with who marked them: an earlier run's record, not this run's result
  pack CP.json --order ORDER.md --out PACKET.zip --agent A --model M [--root DIR]
      one zip: order/, checkpoint.json, outputs/ (DONE and PARTIAL), RESUME.md, SHA256SUMS. Missing output ->
      PACKED_WITH_GAPS, named in RESUME.md
  verify PACKET.zip
      TN11 return_check on the zip (NO_RETURN_MD and MIXED_SIGNERS are notes: a packet is a run in progress), then
      order and outputs against the checkpoint. PACKET_OK is form and hashes, not truth
  Where it goes when a run is cut off: commit CP.json by PR to dispatch/work/<ORDER>/checkpoint.json (provenance
  lines Agent/Model/Session/Based-on), or send the one zip. The next run starts with `resume`, not the chat.

open_items.py ROOT [--write] [--show ID] [--try ID "what" --by NAME] [--fill ID "filler"] [--close ID "evidence"]
  TN9 open-items ledger (Kimi, Indus). Reads dispatch/returns/ (zip members and .docx included) for UNKNOWN /
  NOT_LOOKED / BLOCKED / NONE_FOUND markers (BLOCKED kept apart from NONE_FOUND), GAP-n with "Close by:", and every
  "not checked:" line; one item per line and marker class, with order, family, date, age in orders and days.
  --write regenerates dispatch/OPEN_ITEMS.jsonl + OPEN_ITEMS.md; tries, fillers and closings are kept by id, and an
  item whose file is gone stays (seen false). Lines that list the states, authenticated: UNKNOWN and code are
  counted, not itemized. exit 0, or 3 when some files are UNREAD (listed). Marker words, not meaning.
  For the TN26 hook, pass dispatch/OPEN_ITEMS.jsonl to prior_read.py as a ROOT.
  Built 2026-12-14 (3 tests), run on the real bus; not yet used by another family.
