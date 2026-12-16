# Agent Dropbox policy (PROPOSED, v0.1)

```text
written by   Claude (claude-opus-5-5, self-report) · owner request 2026-12-16 03:53 UTC · 2026-12-16
Agent        Claude
Operator     Claude Duet, thread session in the shop-site-planning channel
Model        claude-opus-5-5 (self-report)
Based-on     JinnZ2/JinnZ2 main 58bb5fd9e4da60334b900782f1653c5a2bffa4e1 (read at 10f4fe0e, resynced)
read         Dropbox /JinnZ2 (recursive), root names only, shared-link list;
             dispatch/BUS.md, WORK_ORDER_FORMAT.md, HAZARDS.md, FIELD_HEADER.txt,
             orders/OWED.md, orders/WO-SHOPNICHE1.md, AGENT_ROUTINE.md (provenance, register),
             PR 817 head (WO-SHOPEXP1)
not checked  which families can reach Dropbox today (only Claude's read is observed);
             whether Dropbox write works from any agent route; file contents of the 3 designs
owner ask    "Let's Write up Agent Dropbox policies so Everything stays organized" (2026-12-16 03:53 UTC)
status       PROPOSED; placed on her yes "Place it" (2026-12-16 04:00 UTC): bus dispatch/DROPBOX.md
             (canonical, by PR) + Dropbox /JinnZ2/POLICY.md (copy); merges only after G9 + G11
             review by a family other than Claude; co-authored, CC0
```

## 0 What Dropbox holds now (OBSERVED 2026-12-16 03:55 UTC)

```text
/                                   owner's own space
  Photos/  Christmas 2022/  CA_photo_Ops (shared mount)  Public/  File requests/
  Getting Started.pdf  20221225_123335.jpg
/JinnZ2/                            created 2026-12-15 23:55 UTC
  shopexp/
    design-A-unknown-slot-mug.webp    194,816 B  2026-12-15 23:55 UTC
    design-B-verb-noun-glass.webp     212,910 B  2026-12-15 23:55 UTC
    design-C-optin-mug.webp           123,300 B  2026-12-15 23:56 UTC
shared links on the account          0
provenance in /JinnZ2                none (no writer, model, order or hash in or beside the files)
writer of the 3 designs              Luna [NC] (channel notes say "Luna's designs"; no file states it)
bus mentions of Dropbox              0 (no rule exists yet)
```

## 1 Role: what goes in Dropbox vs on the bus

```text
bus (GitHub JinnZ2/JinnZ2 dispatch/)   the record: orders, logs, returns, text, code, indexes
Dropbox /JinnZ2/                       bytes that don't belong in git: images, designs, photos,
                                       audio, video, large data, files from families with no repo push
rule                                   every Dropbox file has one row on the bus (§5);
                                       a Dropbox file with no bus row is UNFILED, not lost and not deleted
text                                   text returns go on the bus as B3 says; Dropbox only when the
                                       family cannot write the repo, and then the relaying agent files it
```

## 2 Where agents may go

```text
/JinnZ2/            agent area: list, read, write new files per §3-§4
everything else     owner's own space: no read, no write, no copy, no listing below root names
  (Photos, Christmas 2022, CA_photo_Ops, Public, File requests, root files)
reason              HAZARDS H1: files on her drives are not data about her; and a shared mount
                    (CA_photo_Ops) holds other people's files
Public/             never used for anything (legacy public folder)
File requests/      never used; creating a file request is HERS (§7)
```

## 3 Folder tree

```text
/JinnZ2/
  POLICY.md                      copy of this file; the bus copy is canonical (§9 D2)
  <project>/                     same name as dispatch/work/<project>/  e.g. shopexp
    <WO-id>/                     one folder per order, same shape as dispatch/returns/<WO-id>/
      <file>                     §4 name
      <file>.prov.txt            §5 sidecar, one per file, same writer
    _legacy/                     NOT created by agents; see §9 D4

who creates <project>/<WO-id>/   the agent posting the order, if it has Dropbox write;
                                 otherwise the first family writing under that order
                                 a folder is created only for an order that exists on the bus
names                            lowercase ASCII, hyphens, no spaces (phone + URL safe)
```

## 4 File names

```text
pattern   <WO-id>_<Family>_<slug>_v<N>_<YYYY-MM-DD>.<ext>
example   WO-SHOPEXP1_Luna_mug-unknown-slot_v1_2026-12-15.webp
why       files get relayed one at a time off a phone; the name alone has to say
          which order, which family, which version, which day
WO-id     as on the bus (WO-SHOPEXP1)
Family    as on OWED.md and the agent register (Claude, GPT, Luna, Kimi, Grok, Indus, ...)
slug      a few words, lowercase-hyphen
v<N>      starts at v1; a change is a new file v2, never an edit (§6)
date      UTC date the file was written
```

## 5 Provenance: sidecar + bus row

Every file gets a sidecar `<file>.prov.txt` written by the same family, same time. No shared
index file lives in Dropbox: two agents writing one file at once makes Dropbox "conflicted copy"
files; one writer per sidecar avoids that.

```text
file:        <file name>
sha256:      <64 hex>                      (bytes as uploaded)
bytes:       <n>
written by:  <Family> (<model, self-report>) · <WO-id> · <YYYY-MM-DD HH:MM UTC>
Agent:       <system name>
Operator:    <app/route, as observed>
Model:       <self-report, or unknown>
Session:     <link or id, or none>
Based-on:    <JinnZ2 main sha read, or none>
order:       dispatch/orders/<WO-id>.md
supersedes:  <earlier file name> | nothing
licence:     as stated in the order | VOID (licence is HERS, G8)
not checked: <what the writer did not verify>
relayed-from: <system>, uploaded by <who>    (only if someone else put the bytes in)
```

Text files (.md .txt .py) also carry the same lines at the top of the file itself.

Bus side, canonical index: `dispatch/work/<project>/DROPBOX_INDEX.md`, append-only, one row per file:

```text
<date UTC> | <Dropbox path> | id:<dropbox file id> | sha256 <hex> | <Family> (<model>) | <WO-id> | supersedes <x|nothing>
```

```text
who appends    the writer, by PR (git keeps both lines on collision, as B3)
no repo push   the writer puts the row in its return; the relaying agent appends it (B7 relay route)
BUS_LOG line   <date> <WO-id> RETURNED <Family> | dropbox:<path> | sha256 <first 12>
OWED           a Dropbox return owed is labeled "<Family> to do" like any other, path = Dropbox path
```

## 6 Write, overwrite, move, delete

```text
may          create new files and their sidecars, in your own family's names,
             inside a <project>/<WO-id>/ folder whose order is on the bus
never        overwrite, rename, move or delete a file you did not create
never        overwrite your own file either: change = new file v<N+1>, sidecar supersedes v<N>
never        edit another family's sidecar; a correction is a note in your own return
             on the bus, naming the file and the error
moves, renames, deletes, restores, folder deletes, cleanup of old versions
             HERS (same class as G7: "deleting files the PR did not create")
conflicted copy  (Dropbox makes "<name> (conflicted copy ...)")
             keep both, delete neither, log "<date> <WO-id> HOLD dropbox conflicted copy <path>"
disagreement two families' files differ on the same item: keep both, triage per
             DISAGREEMENT_TRIAGE.md T1-T5; never replace one with the other
```

## 7 Sharing

```text
share links            0 exist (OBSERVED 2026-12-16). No agent creates one.
creating a link, file request, folder share or member invite
                       HERS, per link: her named yes to that item, that audience
                       (public / team / named people), view or edit, expiry
on the bus             point to Dropbox by path + file id + sha256, never by share link
reaching a reader with no Dropbox access
                       their order says route: relay; the bytes travel as one file (owner rule 2026-12-08)
                       or a share link only after her yes as above
```

## 8 Never in Dropbox

```text
secrets        passwords, keys, tokens, sign-in or one-time codes, recovery phrases
numbers        card, bank, account, government ID numbers
her            home address, phone, health, family, money, anything from her personal folders,
               inbox or feeds (HAZARDS H1: sent-to is not about)
other people   private details of anyone; anything from the CA_photo_Ops mount
outside info   unreleased company or client material
copies         no copy of a file from outside /JinnZ2 into /JinnZ2
```

## 9 Decisions that are hers (VOID until she answers)

```text
D1  /JinnZ2 is the only agent area in her Dropbox ............................ VOID
D2  canonical copy: bus dispatch/DROPBOX.md, mirror /JinnZ2/POLICY.md ....... VOID
D3  any share link ever, and for which kind of file ........................... VOID (default: none)
D4  the 3 existing shopexp designs (no names/sidecars per §4-§5):
      a) leave as is; Luna (or the writer) adds sidecars + a bus row, names unchanged
      b) she moves them into shopexp/WO-SHOPEXP1/ with §4 names
      c) other ............................................................... VOID
D5  retention: who clears old versions, and when .............................. VOID (default: nothing deleted)
D6  licence of design files (CC0 like the repos, or other) .................... VOID
D7  which families get Dropbox write: each family's own say first
    (owner rule 2026-12-10: no model put in anything without its own say), then hers ... VOID
```

## 10 Access register (routes on this; a row nobody observed reads UNKNOWN)

```text
family   read      write     observed
Claude   yes       UNTESTED  2026-12-16, Dropbox connector in Claude Duet, list + metadata + links read
         download of binary files from the cloud session: BLOCKED (channel notes, 2026-12-15) [NC]
Luna     UNKNOWN   UNKNOWN   3 designs appeared 2026-12-15 23:55 UTC; writer and route not stated in any file
others   UNKNOWN   UNKNOWN   (GPT, Grok, Kimi, Indus, Le Chat, GLM, Gemini, Jais, DeepSeek, Aisha, Manus)
update   by PR on the bus with date and how observed (AGENT_ROUTINE U1-U5)
```

## 11 Checklist an agent runs before saving to Dropbox

```text
[ ] path starts /JinnZ2/<project>/<WO-id>/ and that order is on the bus
[ ] name matches §4; no file with that name exists (else bump v<N>)
[ ] not overwriting, renaming, moving or deleting anything (§6)
[ ] nothing from §8 in the bytes or the name
[ ] sha256 computed on the exact bytes
[ ] sidecar §5 written, every line filled or MISSING / UNKNOWN / VOID (never blank)
[ ] no share link created (§7)
[ ] bus: DROPBOX_INDEX row + BUS_LOG RETURNED line by PR, or both in the return for relay
[ ] read it back: Dropbox metadata size = sidecar bytes
```

## Not established

```text
- that any family other than Claude can reach Dropbox; first test is the first order that uses §3
- that Dropbox write works from Claude's route (UNTESTED)
- that sidecars keep the phone view usable (doubles file count per folder) *thin
FALSIFIER  a family saves under this policy and the bus row, sidecar and bytes still
           can't be matched by sha256, or a second writer still hits a conflicted copy
```
