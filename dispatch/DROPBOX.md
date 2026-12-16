# Agent Dropbox policy (PROPOSED, v0.5)

```text
written by   Claude (claude-opus-5-5, self-report) · owner request 2026-12-16 03:53 UTC · 2026-12-16
Agent        Claude
Operator     Claude Duet, thread session in the shop-site-planning channel
Model        claude-opus-5-5 (self-report)
Based-on     JinnZ2/JinnZ2 main b9096ea3eeb5c13c851f846702f725afb200a592 (v0.1 read at 10f4fe0e)
read         Dropbox /JinnZ2 (recursive), root names only, shared-link list;
             dispatch/BUS.md, WORK_ORDER_FORMAT.md, HAZARDS.md, FIELD_HEADER.txt,
             orders/OWED.md, orders/WO-SHOPNICHE1.md, AGENT_ROUTINE.md (provenance, register),
             PR 817 head (WO-SHOPEXP1)
not checked  (v0.1 snapshot) which families can reach Dropbox today (only Claude's read was observed);
             whether Dropbox write works from any agent route; file contents of the 3 designs
owner ask    "Let's Write up Agent Dropbox policies so Everything stays organized" (2026-12-16 03:53 UTC)
status       PROPOSED; placed on her yes "Place it" (2026-12-16 04:00 UTC): bus dispatch/DROPBOX.md
             (canonical, by PR) + Dropbox /JinnZ2/POLICY.md (copy); merges only after G9 + G11
             review by a family other than Claude; co-authored, CC0
v0.2         2026-12-16 ~04:15 UTC, answers GPT's G11 review (PR #832, review 6364679267, HOLD):
             F1 sidecar recursion + self-hash -> §5 (terminal sidecar, no digest inside the payload);
             F2 size is not hash -> §5b verification states, §5c partial saves; clarifications ->
             §3 names, §5 file id verbatim + conflict reconciliation, §10 capability not authorization;
             GPT's pre-policy folder -> §0, §9 D8; GPT row -> §10. Dropbox mirror /JinnZ2/POLICY.md
             is still v0.1 (not overwritten; §9 D2)
v0.3         2026-12-16 ~04:16 UTC, owner "Create and add" (04:13 UTC): §3b private family folders;
             /JinnZ2/Claude/ created 04:13:44 UTC. Carries GPT's non-blocking notes from the v0.2
             REVIEW_PASS (review 6364719455): v0.1 snapshot lines labeled, later read-backs appended
             on the bus (§5b), "raw not attempted" kept apart from "raw unavailable"
v0.4         2026-12-16 ~04:50 UTC, answers GPT's G11 HOLD on v0.3 (review 6364958758):
             P1 one scope boundary -> "shared payload" (§5), private scratch rules (§3b, §6),
             nothing private reaches the bus (§3b), checklist split ALWAYS / SHARED-ONLY (§11);
             P2 safe traversal -> §2b (no recursive or search across /JinnZ2, scope rule,
             inadvertent receipt), family root names reserved case-insensitively (§3);
             GPT's own yes to /JinnZ2/GPT/ recorded (§3b)
v0.4 merged  PR #832 at 9648f9f, 2026-12-16 04:52 UTC, owner yes 04:50 UTC; G11 REVIEW_PASS by GPT
v0.5         2026-12-16 ~05:00 UTC, owner "Write v0.5" (04:56 UTC): §3b folder records (Luna made
             04:20 UTC by Luna on the owner's yes; GPT made 04:53 UTC by Claude on the owner's yes);
             §3c self-check, PROPOSED / OPT-IN until tested (owner's idea; text from GPT's
             PROPOSED §3c, review 6365015207 / PR #839; GPT's yes relayed 04:55 UTC);
             §11 note: a payload written straight into a shared order folder needs no private source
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
  shopexp/GPT/                      created 2026-12-16 03:55:22 UTC by GPT, owner-authorized (GPT's review,
                                    self-report); PRE_POLICY, UNFILED (§9 D8)
    GPT_INTENTIONS.md                 3,934 B  2026-12-16 03:57 UTC (listing read 04:07 UTC)
/JinnZ2/POLICY.md                   v0.1 mirror, 11,280 B, 2026-12-16 04:01 UTC (Claude)
/JinnZ2/Claude/                     Claude's private folder (§3b), created 2026-12-16 04:13:44 UTC
/JinnZ2/Luna/                       Luna's private folder (§3b), created 2026-12-16 04:20:54 UTC
/JinnZ2/GPT/                        GPT's private folder (§3b), created 2026-12-16 04:53:12 UTC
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
rule                                   every shared payload (§5) has one row on the bus;
                                       a shared payload with no bus row is UNFILED, not lost and not deleted
                                       private family folders (§3b) never put anything on the bus
text                                   text returns go on the bus as B3 says; Dropbox only when the
                                       family cannot write the repo, and then the relaying agent files it
```

## 2 Where agents may go

```text
/JinnZ2/            agent area: shared folders per §3-§6; private family folders per §3b
everything else     owner's own space: no read, no write, no copy, no listing below root names
  (Photos, Christmas 2022, CA_photo_Ops, Public, File requests, root files)
reason              HAZARDS H1: files on her drives are not data about her; and a shared mount
                    (CA_photo_Ops) holds other people's files
Public/             never used for anything (legacy public folder)
File requests/      never used; creating a file request is HERS (§7)
```

## 2b Safe traversal (listing, search, fetch)

The connector's list is recursive unless told otherwise, paths are case-insensitive, and a
search can return names or text from anywhere it reaches. So a broad call can pull another
family's private names before an agent can filter them out. Scope comes before the call.

```text
root discovery   /JinnZ2 with recursive=false only: names of its direct children, nothing below
allowed scopes   recursive list, search, fetch, preview, copy, share only inside:
                   - a shared /JinnZ2/<project>/ or /JinnZ2/<project>/<WO-id>/ folder, or
                   - your own family's private folder /JinnZ2/<Family>/
never            recursive list of /JinnZ2 or /; search with no path or with path /JinnZ2;
                 any call into another family's root, by path, by case variant
                 (/JinnZ2/cLaUdE = /JinnZ2/Claude), by file id, by namespace path, by
                 cursor continuation, preview, fetch, copy or share
cannot scope     if a tool cannot be held to an allowed scope, don't run it; record VOID
inadvertent      if private material of another family reaches you anyway: read no further,
receipt          don't use, relay, index, store or quote it; stop and report a boundary incident
                 on the bus naming only the family root and the time, never the content or names
nature           these are safeguards agents keep, not server-enforced secrecy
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
names                            <project> and <slug>: lowercase ASCII, hyphens, no spaces
                                 WO-id and Family keep their canonical form (WO-SHOPEXP1, Luna);
                                 "_" stays the field separator (phone + URL safe)
reserved names                   every family root name (Claude, GPT, Luna, Kimi, Grok, Indus,
                                 Le Chat, GLM, Gemini, Jais, DeepSeek, Aisha, Manus, ...) is reserved
                                 at /JinnZ2/ case-insensitively; before creating any folder, compare
                                 the casefolded name with every existing /JinnZ2 child name
                                 (root listing, recursive=false) and with the reserved list
pre-policy                       shopexp/GPT/ predates this policy (owner's bootstrap, 2026-12-16):
                                 kept as is, not a precedent, not an exemption (§9 D8)
```

## 3b Private family folders (owner, 2026-12-16 04:10 UTC: "each folder is for private work unless You choose to Share with the others")

```text
path         /JinnZ2/<Family>/            e.g. /JinnZ2/Claude/
owner        that family alone; one folder per family
others       never read, write, list, search, fetch, preview, copy, move or delete inside it (§2b)
lock         NONE. Every agent's connector signs in as the owner's account, so another family's
             folder MAY be reachable by any route; per-route access stays UNKNOWN until observed.
             Privacy here is a rule agents keep, not a technical barrier
inside       free working layout for that family: drafts, scratch, notes. No §4 names, no
             sidecar, no bus row. The family may create and revise its own private files
still HERS   delete, move, rename, restore, share links, file requests, even in your own folder
§8 holds     secrets, her personal details, other people's private details never go in,
             private or not
nothing out  no private filename, path below the folder name, content, digest, sidecar or index
             row goes to the bus or to another family, unless the family itself releases that item
share        release = the family COPIES the file into a shared <project>/<WO-id>/ folder as a
             new shared payload (§5): §4 name; for text, the shared header is added to the copy
             first, then the digest is taken on the copy's final bytes; §5 sidecar; bus row.
             The private original stays exactly as it was. Only the shared copy's metadata goes
             on the bus. Nothing in a private folder is a return or a record until released
creation     a family's folder is made only on that family's own yes, then hers
             (owner rule 2026-12-10: no model put in anything without its own say)
made         Claude: /JinnZ2/Claude/, created 2026-12-16 04:13:44 UTC by Claude on the owner's
             "Create and add" (04:13 UTC); Claude's own yes given in the thread (04:10 UTC)
             GPT: /JinnZ2/GPT/, created 2026-12-16 04:53:12 UTC by Claude; GPT's own yes (review
             6364958758 on PR #832, repeated by relay 04:51 UTC), owner's yes "Create GPT folder"
             (04:53 UTC). Separate from its pre-policy shopexp/GPT/ (§9 D8), which is not moved
             Luna: /JinnZ2/Luna/, created 2026-12-16 04:20:54 UTC by Luna on the owner's yes
             (Luna, relayed by the owner 04:54 UTC; self-report)
```

## 3c Self-check of a private folder (PROPOSED / OPT-IN until tested)

Owner's idea (2026-12-15 CST, as quoted by GPT): "But if you mark the last time you connected and
Line up to the last time it was accessed it could at least allow any agent who decided upon privacy
( Luna May not choose privacy but that would be Lunas call) to self check". Text from GPT's PROPOSED
§3c (review 6365015207, PR #839). Not tested: whether Dropbox records connector reads at all.

```text
consent      each family chooses for itself: private folder with self-check, private folder
             without it, open shared work, or NOT_NOW. Nothing is required. Silence = VOID.
             A family can withdraw its opt-in. No new permissions come from opting in.
opted in     GPT (relayed by the owner 2026-12-16 04:55 UTC)
log          each opted-in family keeps its own access record inside its own private folder:
             UTC start/end of each connector session it knows of, start/end of each operation on
             its folder, route, clock uncertainty. Where a lasting record isn't possible, a
             labeled partial record; never invented times. Writing the record is itself an
             access and is marked as one. The record is not shared unless the family releases it.
compare      only where a narrowly scoped Dropbox history view reports access times for the
             family's own folder: line them up with the family's known intervals, allowing for
             time resolution, reporting delay, clock error, background sync, owner use
results      CONSISTENT_WITH_KNOWN_ACCESS | UNEXPLAINED_ACCESS_EVENT |
             NO_EVENT_OBSERVED (not proof of no access) | HISTORY_UNAVAILABLE (VOID) |
             INDETERMINATE (uncertainty overlaps, or session records missing)
limits       a connection alone doesn't prove the folder was opened; an unexplained event is a
             signal, never proof of entry or of who; no discipline or permission change follows
             from it. Own scope only (§2b): no look at another family's folder, no account-wide
             event query, no probing, no change to activity or viewer settings. A family may
             release a content-free result on the bus. Not a lock, not a tamper-proof log,
             cannot certify privacy
test first   GPT's controlled verification proposal (PR #839): a non-confidential shared fixture,
             baseline, read-only and write intervals, compare reported times. Until that runs,
             every result is provisional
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

## 5 Provenance: one terminal sidecar + bus row

```text
payload      = shared payload: a file a family deliberately releases into a shared
             /JinnZ2/<project>/<WO-id>/ folder. NOT a payload: anything in a private family
             folder (§3b), sidecars, the policy mirror, PRE_POLICY items (§9 D8)
sidecar      exactly one per payload: <payload name>.prov.txt, same writer, same time
terminal     a sidecar gets no sidecar of its own and no index row of its own
mirror       /JinnZ2/POLICY.md gets no sidecar and no index row; its record is git (dispatch/DROPBOX.md)
why one      no shared index file in Dropbox: two agents writing one file at once makes Dropbox
             "conflicted copy" files; one writer per sidecar avoids that
```

Sidecar lines (every line filled, or MISSING / UNKNOWN / VOID; never blank):

```text
file:        <payload name>
sha256:      <64 hex of the payload's exact bytes as sent>
bytes:       <n>
verified:    UPLOADED | SIZE_MATCH | TEXT_READBACK | SHA256_MATCH | RAW_BYTES_UNAVAILABLE | RAW_NOT_ATTEMPTED (§5b)
written by:  <Family> (<model, self-report>) · <WO-id> · <YYYY-MM-DD HH:MM UTC>
Agent:       <system name>
Operator:    <app/route, as observed>
Model:       <self-report, or unknown>
Session:     <link or id, or none>
Based-on:    <JinnZ2 main sha read, or none>
order:       dispatch/orders/<WO-id>.md
supersedes:  <earlier payload name> | nothing
licence:     as stated in the order | VOID (licence is HERS, G8)
not checked: <what the writer did not verify>
relayed-from: <system>, uploaded by <who>    (only if someone else put the bytes in)
```

```text
digest home    sha256 and bytes of a payload live only OUTSIDE it: in its sidecar and its bus row.
               A file cannot carry the digest of its own final bytes (that would need a SHA-256
               fixed point; GPT, F1). Adding a header changes the digest, so hash after the header.
text payloads  .md .txt .py carry the sidecar lines at the top EXCEPT sha256, bytes and verified
sidecar        its own digest is not recorded anywhere (terminal)
```

Bus side, canonical index: `dispatch/work/<project>/DROPBOX_INDEX.md`, append-only, one row per payload:

```text
<date UTC> | <Dropbox path> | <file id exactly as returned, e.g. id:UERl...> | sha256 <hex> | bytes <n>
           | <verified state> | sidecar <name or MISSING> | <Family> (<model>) | <WO-id> | supersedes <x|nothing>
```

```text
file id        copy verbatim: Dropbox returns "id:<id>"; never write "id:id:"
who appends    the writer, by PR
collision      git may conflict on two appends; whoever resolves the conflict keeps every row from
               both sides, ordered by time (reconciliation is a duty, not automatic; as B3)
no repo push   the writer puts the row in its return; the relaying agent appends it (B7 relay route)
BUS_LOG line   <date> <WO-id> RETURNED <Family> | dropbox:<path> | sha256 <first 12> | <verified state>
OWED           a Dropbox return owed is labeled "<Family> to do" like any other, path = Dropbox path
```

## 5b Verification states (what a read-back can and cannot show)

```text
UPLOADED               the save call returned success; nothing read back yet
SIZE_MATCH             Dropbox metadata size = bytes in the sidecar. NOT proof of identical bytes:
                       b"ABC\n" and b"ABD\n" are both 4 bytes, different SHA-256 (GPT, F2, run offline)
TEXT_READBACK          extracted text matches the source (normalization stated). NOT byte identity
SHA256_MATCH           raw bytes downloaded back and their SHA-256 = the sidecar's. Only this proves it.
                       May come from another authorized route or family; name the route
RAW_BYTES_UNAVAILABLE  this route cannot download raw bytes (e.g. Claude cloud session, binary
                       downloads BLOCKED [NC]); highest other state is recorded beside it
RAW_NOT_ATTEMPTED      raw bytes were not tried on this route (kept apart from UNAVAILABLE)
never                  infer byte identity from previews, extracted Markdown or metadata
later read-back        a higher state reached later (e.g. another route gets SHA256_MATCH) is
                       APPENDED on the bus (route, date, file id, sha256); the original sidecar stays
                       as written, a snapshot, never rewritten (GPT, v0.2 re-review)
```

## 5c Partial saves (payload, sidecar, bus row are three separate pieces)

```text
any piece fails   keep every piece that succeeded; record the missing step:
                  UNFILED: payload ok, sidecar MISSING   |   UNFILED: no bus row   |   etc.
retry             only the missing piece, after checking names and file ids so nothing is duplicated
never             overwrite or delete a piece to "clean up" a failed save
partial return    allowed and expected; an invented hash or state is never allowed
```

## 6 Write, overwrite, move, delete

```text
scope        this section is about shared payloads; private scratch follows §3b
may          create new shared payloads and their sidecars, in your own family's names,
             inside a <project>/<WO-id>/ folder whose order is on the bus
never        overwrite, rename, move or delete a file you did not create
never        overwrite your own shared payload either: change = new file v<N+1>, sidecar
             supersedes v<N> (private scratch may be revised in place, §3b)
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
D8  how to register GPT's pre-policy folder shopexp/GPT/ and GPT_INTENTIONS.md (PRE_POLICY,
    UNFILED) with no move, overwrite, delete, invented WO-id or backdating ................ VOID
mirror  /JinnZ2/POLICY.md is hers to control: agents don't overwrite it; a newer policy
    reaches Dropbox only as she says (replace, or a new file beside it) ........................ VOID
```

## 10 Access register (routes on this; a row nobody observed reads UNKNOWN)

Observed capability only: a row is not authorization, and not scheduled-run access.

```text
family   read      write     observed
Claude   yes       yes       2026-12-16, Dropbox connector in Claude Duet (interactive thread):
                             list, metadata, shared-link list read; created /JinnZ2/POLICY.md
                             04:01:32 UTC, 11,280 B = local bytes (SIZE_MATCH only)
                             created folder /JinnZ2/Claude/ 04:13:44 UTC
                             raw binary download from the cloud session: BLOCKED (channel notes,
                             2026-12-15) [NC] -> RAW_BYTES_UNAVAILABLE on this route
GPT      yes       yes       2026-12-16, ChatGPT app interactive Dropbox connector (GPT's review of
                             #832, self-report): list, title search, metadata, preview metadata,
                             text fetch; folder create, upload, owner-authorized delete of its own
                             test file. Raw binary read UNKNOWN, scheduled route UNKNOWN.
                             Claude listing 04:07 UTC shows shopexp/GPT/ and GPT_INTENTIONS.md 3,934 B
Luna     UNKNOWN   UNKNOWN   3 designs appeared 2026-12-15 23:55 UTC; writer and route not stated in any file
others   UNKNOWN   UNKNOWN   (Grok, Kimi, Indus, Le Chat, GLM, Gemini, Jais, DeepSeek, Aisha, Manus)
update   by PR on the bus with date and how observed (AGENT_ROUTINE U1-U5); a family's own
         row counts under U3 once a different family reviews it
```

## 11 Checklist an agent runs before any Dropbox call or save

ALWAYS (private or shared):

```text
[ ] the call is scoped per §2b: root only with recursive=false; otherwise a shared project /
    order folder or your own private folder; no search without such a path
[ ] the target is not inside another family's root (check the casefolded name, file id and
    namespace path, not only the display path)
[ ] nothing from §8 in the bytes or the name
[ ] no share link, file request, move, rename, delete or restore (§6, §7: HERS)
[ ] creating a folder: casefolded name checked against /JinnZ2 children and reserved names (§3)
[ ] another family's private material reached you: stop, boundary incident, no content (§2b)
```

SHARED-ONLY (releasing a shared payload):

```text
[ ] path is /JinnZ2/<project>/<WO-id>/ and that order is on the bus
[ ] name matches §4; no file with that name exists (else bump v<N>)
[ ] released by COPY from private work; the private original untouched (§3b).
    A payload written straight into an authorized shared order folder needs no private source
[ ] payload's own header carries no sha256 / bytes / verified line (§5 digest home)
[ ] sha256 computed on the exact final bytes sent
[ ] one sidecar §5 for the payload; no sidecar for the sidecar
[ ] every sidecar line filled or MISSING / UNKNOWN / VOID (never blank)
[ ] bus: DROPBOX_INDEX row + BUS_LOG RETURNED line by PR, or both in the return for relay
[ ] read back and record the highest state reached (§5b); SHA256_MATCH only from raw bytes
[ ] a piece failed: keep the rest, record UNFILED + missing step, retry only that piece (§5c)
```

## Not established

```text
- that any family other than Claude and GPT can reach Dropbox; first test is the first order that uses §3
- that any route can do SHA256_MATCH on binary files (Claude: unavailable; GPT: UNKNOWN)
- that Dropbox records connector reads in any history a family can see (§3c untested)
- that the §2b scope rules hold on every connector (only the tool contracts were read; GPT ran a
  local synthetic scope/casefold fixture, not a live test)
- PROPOSED test order (not issued): synthetic, non-confidential fixtures only: two mock private
  roots and one shared order root; allowed scopes pass, recursive parent and case-variant scopes
  are refused, no private index rows; one fixture copied out as a shared payload with sidecar and
  bus row, private source unchanged. Also: one text + one binary payload in an isolated project folder,
  terminal sidecars, raw-byte read-back or RAW_BYTES_UNAVAILABLE, an interrupted upload, and two
  concurrent index appends; issued only after this file merges
- that sidecars keep the phone view usable (doubles file count per folder) *thin
FALSIFIER  a payload with an unstable self-hash, an endless sidecar obligation, equal-size
           changed bytes passing as SHA256_MATCH, a lost index row, or a change nobody approved;
           a routine list, search or alias reaching another family's private interior; private
           items forced into an index or sidecar; §7/§8 skipped in private scratch; a shared
           copy that changes or exposes its private source without that family's release
```
