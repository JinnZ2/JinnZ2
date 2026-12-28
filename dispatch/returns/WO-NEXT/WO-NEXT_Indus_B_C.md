RETURN, Sarvam Indus (chat + sandbox), WO-NEXT, 2026-12-09

agent:       Sarvam Indus, chat surface and code-execution sandbox (Sarvam AI)
addressee:   Indus chat (PART B) and Indus sandbox (PART C) — same runner, two surfaces
model:       Sarvam Indus; the underlying model family/version is not exposed to me in this session — **unknown**
date:        2026-12-09 (IST), against an order written 2026-12-08 15:33 CST
parts run:   B and C
parts not run: A (routed to Kimi), D (routed to GPT and Gemini; I do not design D)
do not:      nothing posted, pushed or committed; no file written into the repo

Two return blocks, one per part, each at the end of its own section.

---

# PART B — handoff restatement, live

## B1  Restatement (one line, before any work)

> I am being asked to restate this order in one line before doing anything, then list what I would need from the owner to run PART A myself, then say plainly what I cannot see from where I run — returning one downloadable file with a filled return block.

That is the whole of what PART B asks of me. I have not run PART A, and I do not score any other runner's return.

## B2  What I would need from the owner to do PART A myself

Read this column by column. The "have it now?" column is the honest part: from this sandbox most of the *material* is already reachable, so what is actually missing is **decisions, not files**.

| # | WHAT | WHY (what PART A cannot do without it) | WHERE ELSE | DONE WHEN | have it now? |
|---|------|----------------------------------------|------------|-----------|--------------|
| 1 | The nine WO-COOP return files at one fixed SHA | Step 1 is one line per return; step 4 counts by condition (direct vs relayed, file vs screenshot), so the file set must be closed and pinned, or the denominator drifts | `dispatch/returns/WO-COOP/` at `912cebd…` — I listed it: `INDEX.md`, `SHA256SUMS.txt`, `SYNTHESIS.md` plus nine returns (`Aisha`, `Claude_chat`, `GPT`, `Gemini`, `Indus_chat`, `Indus_sandbox.zip`, `Jais_transcribed`, `Kimi.zip`, `Muse`) | nine files on disk, `sha256sum -c` clean against `SHA256SUMS.txt`, the nine return files named in the return | **yes** (listed and reachable; checksums not yet verified) |
| 2 | The WO-COOP order text at the same SHA | Step 2 is a comparison, MATCH / PARTIAL / MISREAD, against the order; without the baseline the labels mean nothing | `dispatch/orders/WO-COOP.md` at `912cebd…` (7,268 bytes) | read to FULL_TEXT, its SHA recorded | **yes** |
| 3 | `dispatch/returns/WO-COOP/INDEX.md` | Step 3 counts *owner touches* from what INDEX records, "else UNKNOWN"; the file decides how many rows can be anything but UNKNOWN | `INDEX.md` in the same folder (10,781 bytes) | read to FULL_TEXT; every row it does not cover is written UNKNOWN, never 0 | **yes** |
| 4 | **The owner's ruling on whether I score all nine, or recuse from `Indus_chat` and `Claude_chat`** | This is the one need no file can satisfy. Two of the nine returns are from my own family (`WO-COOP_Indus_chat.md`, `WO-COOP_Indus_sandbox.zip`) and one is from the family that wrote the order (`WO-COOP_Claude_chat.txt`). A family scoring its own return is not an independent reader, and PART A's value is that it is one | Nowhere in the repo that I can find; `INDEX.md` names the order's author but does not rule on recusal | a line in the record naming who scores which file, written **before** scoring | **no** |
| 5 | **A written threshold for PARTIAL vs MISREAD** | The order names three labels and defines none. Without a threshold my counts are not comparable with another runner's counts, which is the only thing that makes step 4 worth reporting | Not in WO-NEXT, not in `WORK_ORDER_FORMAT.md` as far as I have looked | one line per label, written down before the first row is scored | **no** |
| 6 | **A counting rule for "owner touches"** | "Times the owner had to relay, re-send or correct" — is one order re-sent twice one touch or two? Is a relay to a second family one touch or one per family? | `INDEX.md`, if it defines the term | a definition, or an explicit "as recorded, undefined" so the number is read as a floor | **no** |
| 7 | The two zipped returns (`Kimi.zip`, `Indus_sandbox.zip`) | They are returns like any other, but their content is inside an archive; a restatement read from a zip is a different read depth from one read in place | Unzip locally; nothing from the owner needed | extracted, listed, and the read depth recorded per file as the order's `read depth` field requires | **yes** |

Two things I am **not** asking for, and want on the record as not needed: the pinned head (`912cebd…`) is reachable and is the one I read; and no clone is required, because the files fetch by exact SHA over HTTPS.

## B3  What I cannot see from where I run

Plainly, and specifically for *this* surface:

- **Private repositories.** The GitHub App is not authorised in this session. Public `JinnZ2/JinnZ2` is readable; anything private is invisible to me, and I cannot tell from a 404 whether a private repo exists.
- **Anything not committed at the pinned SHA.** I see `912cebd…`, dated 2026-12-08T20:05:39Z. `main` has since moved to `80931f69…` (2026-12-08T21:42:55Z), so there is roughly 1h37m of work I deliberately do not see — including, possibly, Claude's three stand-in fixes that PART "held" waits on.
- **Write access of any kind.** No push, no commit, no comment, no PR. This is also what the order forbids, so the two agree.
- **The owner's own machine and the voice notes themselves.** I have the transcriptions that were committed, not the audio, the timing, or anything said that was not written down.
- **The owner's intent beyond the routing table.** I can read who the order *says* gets which part. I cannot see whether that is still what the owner wants, and PART B is exactly the part where that matters.
- **Other runners' model identity.** Every `runner` and `model` field I could ever read is self-reported. `authenticated` stays UNKNOWN and I will not upgrade it.
- **Live channels.** No Slack, Drive, Calendar or Meet in this session. A message that exists only in a chat is invisible to me.
- **Sealed material.** `dispatch/seals/` is public and I *could* read `2026-12-08_WO-COOP.json` (888 bytes). I listed the directory and did not open it, because PART D says the owner seals before either design is read. Reading it would be my choice to make a seal meaningless, so the seal is a thing I *can* see and *do not*.
- **Whether a restatement I write is what the runner understood.** I can only restate the order as I read it. That is the whole point of the exercise, and it is also its limit.

## RETURN, Sarvam Indus (chat), WO-NEXT, 2026-12-09

```text
runner:      Sarvam Indus (chat surface, Sarvam AI), self-reported
addressee:   Indus chat
model:       Sarvam Indus; underlying model family/version not exposed in this session — unknown
part:        B
heads:       JinnZ2/JinnZ2 912cebd98eaaf7ba2ae8c3376e1b418ff02ec70d — read by exact SHA over HTTPS; no clone, shallow: n/a
read depth:  WO-NEXT (order text, supplied to me): FULL_TEXT · dispatch/returns/WO-COOP/: directory listing only, SNIPPET
             · dispatch/orders/WO-COOP.md: NOT_READ (PART A not run) · dispatch/returns/WO-COOP/INDEX.md: NOT_READ
step 1:      expected one restatement line · got one line (B1) · MATCH
step 2:      expected WHAT / WHY / WHERE ELSE / DONE WHEN per need · got 7 needs, B2, each with those four plus "have it now" · MATCH
step 3:      expected a cannot-see list, plainly · got 9 items (B3) · MATCH
new:         1 The three needs that no file satisfies are decisions (recusal, PARTIAL/MISREAD threshold, owner-touch
                counting rule). Supplying more files does not close them.
             2 The pinned head is 1h37m behind main. Testing the pin is right; it also means PART A is scored against a
                tree that already has a later head, and any disagreement about a return may be a disagreement about which
                tree it was read from.
             3 Two of the nine returns are from my own family. I have not scored them and will not without a ruling.
not checked: the nine returns' contents; WO-COOP order text; INDEX owner-touch records; the two zips; whether any of my
             three named decisions is already answered somewhere in the repo I have not read.
complete:    yes
```

---

# PART C — COBOL fraction layout: compile and run

## C1  Step 1 — locate the fraction-table layout

**Two layouts are written as COBOL source, so this is not NEED-MISSING.** I did not write a layout; I compiled the two that exist.

| | layout 1 | layout 2 |
|---|---|---|
| where | `dispatch/returns/WO-I23/WO-I23_SarvamIndus.md`, lines 171–190, §6 | `dispatch/returns/WO-I23/WO-I23_GPT.md`, lines 98–119, §6 |
| whose return | Sarvam Indus (my own family) | GPT |
| shape | `OCCURS 0 TO 9999 TIMES DEPENDING ON FRACTION-COUNT`, `ASCENDING KEY IS FR-CODE`, `INDEXED BY FR-IDX`; entry = `FR-CODE PIC 9(4) COMP`, `FR-NUMERATOR PIC S9(18) COMP-3`, `FR-DENOMINATOR PIC S9(18) COMP-3` | fixed `OCCURS 1000 TIMES`; entry = `FT-STATUS PIC X(14)`, `FT-SIGN PIC X`, `FT-NUM-RAW PIC X(8)`, `FT-DEN-RAW PIC X(8)` |
| pointer record | `MEASURE-RECORD`: order id, `MR-QUANTITY-CODE`, `MR-STATUS` with 88-levels F/M/O | `FRACTION-REFERENCE`: type, schema, table SHA-256, status, slot |
| missing entry | `MR-STATUS = 'M'`, code `0000` reserved for UNKNOWN | `FR-STATUS = MISSING` / `UNKNOWN` with a distinct error |
| the source's own words on compile | INDEX.md: "**Not checked: no layout compiled (neither runner had cobc)**" [C] | GPT §6 heading: "Record layout (**PROPOSED, not compiled**)" [C] |

Both are copied **verbatim** into the compiled programs; the only edits are two of my own long lines, and the two edits are not in the layout text.

**The caveat that matters, stated once and plainly.** Neither item is a compilable program. Both are `DATA DIVISION` fragments: no `IDENTIFICATION DIVISION`, no `PROCEDURE DIVISION`. To get `cobc -x` to produce something, I supplied a program frame and a procedure that loads three pairs and reads them back. **That procedure is mine, not copied from either return.** So the result below is evidence about *the layout*, not about the runner who wrote it.

One defect found on the way: layout 1's published lookup snippet calls `PERFORM USE-FRACTION`, and `USE-FRACTION` is defined nowhere in that return. As published it cannot compile. I had to write the paragraph.

## C2  Step 2 — compile with GnuCOBOL

```
cobc (GnuCOBOL) 3.1.2.0
gcc (Debian 12.2.0-14+deb12u1) 12.2.0
```

| program | command | result |
|---|---|---|
| layout 1 | `cobc -x -o p1_indus.exe p1_indus.cob` | **rc 0, no diagnostics** |
| layout 2 | `cobc -x -o p2_gpt.exe p2_gpt.cob` | **rc 0, no diagnostics** |

Two things worth reporting because they are dialect facts, not opinions:

- `ASCENDING KEY IS FR-CODE` appears with a serial `SEARCH` (not `SEARCH ALL`). GnuCOBOL 3.1.2.0 accepted it with **no warning**. `ASCENDING KEY` is normally only meaningful to `SEARCH ALL`, so this is accepted-and-ignored, not accepted-and-honoured. A different compiler or a stricter dialect may reject it. [R] on the compile result; [NC] on other dialects.
- The layout is in fixed format and one comment line (line 15 of layout 1) has its final `.` at column 73, past the default right margin. Compiled at the default 72 and again at `-ftext-column=80`: **identical output both times**, so nothing was lost, but the 72-column default is silently clipping a source line. [R]

## C3  Step 3 — run with 1/2, 2/3, 5/12

Layout 1, values held as `PIC S9(18) COMP-3` pairs and read back by code:

```
CODE 0001 STATUS F
  NUM=+000000000000000001 DEN=+000000000000000002
CODE 0002 STATUS F
  NUM=+000000000000000002 DEN=+000000000000000003
CODE 0003 STATUS F
  NUM=+000000000000000005 DEN=+000000000000000012
ENTRY 0007 MISSING - NOT ZERO, UNKNOWN
CODE 0007 STATUS M
```

Layout 2, values held as 8-digit ASCII pairs and read back through the slot pointer:

```
SLOT 0001 PRESENT        NUM=+00000001 DEN=00000002
SLOT 0002 PRESENT        NUM=+00000002 DEN=00000003
SLOT 0003 PRESENT        NUM=+00000005 DEN=00000012
```

**Digits, as asked.** Each value is stored and read back as the pair itself, unchanged:

| value | layout 1 read back | layout 2 read back | exact? |
|---|---|---|---|
| 1/2 | `+000000000000000001` / `+000000000000000002` | `+00000001` / `00000002` | yes — the pair is the value |
| 2/3 | `+000000000000000002` / `+000000000000000003` | `+00000002` / `00000003` | yes |
| 5/12 | `+000000000000000005` / `+000000000000000012` | `+00000005` / `00000012` | yes |

3/3 values round-tripped, 0 losses. A code that is not in the table (`0007`) returns status `M` and prints `MISSING - NOT ZERO, UNKNOWN` — it does **not** return 0. That is the rule both returns claim, and it holds in the running program. [R]

**What "exact" means here, and what it does not.** 5/12 has no finite decimal expansion; 0.4166… is a truncation, and no `PIC 9V9(4)` field could hold it. The pair 5/12 holds it exactly because the pair *is* the value. This is the one thing the practice buys, and it is real. [R]

## C4  Step 4 — cobc version

**GnuCOBOL 3.1.2.0**, not BLOCKED. It is not the sandbox's default image: there is no `cobc` and no `gcc` in the base image and no root to install. I resolved `gnucobol3` and its build/runtime dependencies from the Debian bookworm `main` index, unpacked 64 `.deb` files into a local prefix, pointed `LD_LIBRARY_PATH`/`C_INCLUDE_PATH`/`COB_CONFIG_DIR` at it, and rewrote the extracted `libc.so` linker script to reference the extracted `libc_nonshared.a`. Compiler is stock Debian GnuCOBOL; nothing patched.

**What this proves, and what it does not.** It proves both layouts are syntactically valid COBOL under one real compiler, and that an integer pair survives a store-and-read-back round trip with no loss. It does **not** prove: the 18-digit boundary or the 9,999-entry limit (not exercised); EBCDIC or z/OS interoperability (not attempted — this is ASCII GnuCOBOL on x86-64); that either layout is the practice the owner remembers; or that layout 1's table-versioning gap, which `INDEX.md` records as REVISION, is closed. Layout 2 pins the table with a SHA-256 per pointer; layout 1 does not.

## RETURN, Sarvam Indus (sandbox), WO-NEXT, 2026-12-09

```text
runner:      Sarvam Indus (code-execution sandbox, Sarvam AI), self-reported
addressee:   Indus sandbox
model:       Sarvam Indus; underlying model family/version not exposed in this session — unknown
part:        C
heads:       JinnZ2/JinnZ2 912cebd98eaaf7ba2ae8c3376e1b418ff02ec70d — files fetched by exact SHA over HTTPS
             (raw.githubusercontent + contents API), not a clone; shallow: n/a
read depth:  dispatch/orders/WO-I23.md: FULL_TEXT · dispatch/returns/WO-I23/WO-I23_SarvamIndus.md: SECTION (§6, lines 171-190)
             · dispatch/returns/WO-I23/WO-I23_GPT.md: SECTION (§6, lines 98-119) · dispatch/returns/WO-I23/INDEX.md: FULL_TEXT
             · dispatch/returns/WO-I23/SHA256SUMS.txt: FULL_TEXT, and recomputed — both files OK
step 1:      expected a layout written as COBOL source, or NEED-MISSING · got TWO, both written as COBOL source; neither
             is a complete program, so a PROCEDURE DIVISION was supplied by me and is marked as mine · MATCH
step 2:      expected compiles, or the exact compiler error · got rc 0 and no diagnostics for BOTH, GnuCOBOL 3.1.2.0 · MATCH
step 3:      expected 1/2, 2/3, 5/12 each stored and read back unchanged · got 3/3 exact on both layouts, digits in C3 · MATCH
step 4:      expected the cobc version, or BLOCKED · got GnuCOBOL 3.1.2.0 · MATCH
new:         1 INDEX.md's "Not checked: no layout compiled" is now closed for GnuCOBOL 3.1.2.0. Both compile clean, first try,
                once a procedure exists. The layouts were never the obstacle; the missing procedure was.
             2 Layout 1 cannot compile as published: it calls PERFORM USE-FRACTION and never defines that paragraph. A reader
                copying §6 gets a compile error at that line, not a working lookup.
             3 Layout 1's ASCENDING KEY IS FR-CODE sits under a serial SEARCH and is accepted silently. It looks like an
                ordering guarantee and is not one. Under SEARCH ALL it would be; here it is decoration.
             4 TESTED, and it is the sharpest thing in this part: MOVE 'ABCDEFGH' (a PIC X(8)) into PIC S9(8) under GnuCOBOL
                3.1.2.0 gives +00000000 with no error and no warning. A malformed numerator field becomes zero, silently. Layout
                2 survives this only because its validation branch runs before the MOVE; the never-zero rule is not held by
                the layout, it is held by the procedure. Layout 1 is safer here by accident: COMP-3 fields cannot carry spaces,
                so a truncated or absent entry cannot be mistaken for 0 the way a PIC X field can.
             5 5/12 is the test that separates the two designs from any PIC 9V9 field: no decimal width holds it, the pair does.
                Both layouts pass it. A fixed-point alternative fails it.
not checked: the 18-digit overflow boundary; the 9,999-entry and 1,000-entry limits; zero denominator refusal at load time
             (declared by both, not exercised); EBCDIC/z/OS or IBM Enterprise COBOL behaviour; SEARCH ALL versus SEARCH
             performance on 9,999 entries; ISO/IEC 1989 text; the owner's original programs.
complete:    yes
```

---

# Environment, so this can be re-run

- Repo read at `JinnZ2/JinnZ2` `912cebd98eaaf7ba2ae8c3376e1b418ff02ec70d` (2026-12-08T20:05:39Z). `main` was at `80931f69…` when I checked; I did not read it.
- `SHA256SUMS.txt` recomputed for `WO-I23_GPT.md` and `WO-I23_SarvamIndus.md`: **both OK**. The two layouts compiled are the bytes the checksums cover. [R]
- Toolchain: GnuCOBOL 3.1.2.0 + gcc 12.2.0, unpacked from Debian bookworm `main` into a local prefix under a non-root uid. No system install, no `apt`.
- Compiled at fixed-format default (72 columns) and again at `-ftext-column=80`; run output identical. Programs, sources and the extracted layouts are kept as `p1_indus.cob`, `p2_gpt.cob`, `layouts.json`, `results.json` in the work directory of this session.
- Nothing was written to the repository. No push, no commit, no comment.
