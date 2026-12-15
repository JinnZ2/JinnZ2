Agent: GPT / ChatGPT / GPT-6.2 (self-reported)

# RETURN, GPT, WO-I23, 2026-12-08

written by: GPT (GPT-6.2 self-reported) · WO-I23 · 2026-12-08 · co-authored, CC0 (original contribution)

- Addressee: Indus
- Runner: GPT, self-reported; independent return, not Indus's work
- Relay: owner (incoming order); outgoing relay not yet observed
- Authenticated: UNKNOWN
- Head: JinnZ2 2a0f1eba03e68ecfa9994465cce60a260125ebf5, context only; NOT CHECKED as directed (no clone).
- [C] source statement/short quotation; [R] reasoning or recomputation; [NC] not checked. Proposed layouts are not historical artifacts.

## 1 — Batch interchange precedents

The sender and receiver did not need to be executing at the same time. A durable medium (tape, disk data set or transmitted file) held records in a contractually understood format. The sender wrote and closed a batch, the receiver subsequently opened it and verified the controls. COBOL provided record descriptions, file handling, tables and arithmetic; operating-system facilities and industry interchange formats provided additional controls. These were not all compulsory features of the COBOL language.

| Practice | Source quotation and locator [C] | Failure detected or prevented [R], conditional on checking |
|---|---|---|
| Shared copybook | IBM Enterprise COBOL 6.4 Language Reference, COPY statement: “standard file descriptions, record descriptions, or procedures without recoding them.” [S1] | Prevents divergent field offsets, lengths, types and record interpretations when both parties compile against the same version. Does not itself compare versions at runtime. |
| Header/trailer records | Nacha ACH File Overview, Record Sequence: “there is a matching ‘control’ record that ends that section” [S2; typographic quotes normalized]. | Unexpected batch end, missing trailer, mismatched framing, wrong destination when compared against the expected header. |
| Record counts | IBM OS Tape Labels, 1973, Block Count: “the block count is verified at end of data set or end of volume.” [S4; capitalization normalized]. Nacha separately specifies entry/addenda counts at both file and batch level [S3]. | Detects missing or extra blocks/records when counts differ. IBM documented a real default abnormal termination for count discrepancy, unless user exit chose continuation; FEOV exception. A block is not necessarily one logical record. |
| Control totals / arithmetic hash totals | Nacha ACH File Details, Company/Batch Control: “The sum of all the Receiving DFI Identification fields” [S3]. File control rolls up hashes and debit/credit counts and amounts. | Detects some changed, duplicated, or omitted values, including changes to identifiers rather than money. Not collision-resistant; reordering leaves sums unchanged, and compensating errors can preserve totals. |
| Record type codes | Nacha ACH File Overview: “a specific single digit known as a ‘type code.’” [S2; typographic quotes normalized]. Examples: 1 file header, 5 batch header, 6 entry, 7 addenda, 8 batch control, 9 file control/padding distinguished by context. | Misrouting a detail as a header/trailer, illegal ordering, unknown record types. Must check record shape and allowed sequence, not just the first character. |
| Sequence/control numbers | Nacha ACH File Details, trace number: “in ascending sequence that uniquely identifies each entry within a batch and the file.” [S3]. IBM X12 transaction-envelope description additionally describes checking skipped control numbers [S5]. | Duplicate/out-of-order identification; missing items if continuity or an expected roster is specified. Ascending numbers alone do not imply no gaps. Header/trailer matching avoids combining different transactions. |
| Restart/checkpoint | IBM Enterprise COBOL, Setting checkpoints: “Checkpoints are recorded and numbered sequentially. Each checkpoint is saved.” [S6]. | Restarts interrupted batch from a recorded point, rather than restarting everything. This supports recovery, not proof of exactly-once side effects. IBM warns not to alter files between checkpoint and restart. |

**Historical anchor [C]:** the CDC 3300 COBOL reference (February 1969), LIBRARY section [S7], already documented library inclusion via COPY. IBM System/360 OS Tape Labels (April 1973) [S4] documents comparing the accumulated block count to the trailer, with explicit handling on discrepancy. This is historical evidence, not inference from today's syntax alone. Nacha and X12 are concrete interchange analogues, not a claim that their processors all use COBOL.

**Acknowledgment:** IBM's X12 acknowledgment documentation [S8] describes TA1 notifying the sender about header/trailer processing and identifying the interchange by sender ID plus control number. This is precedent for receipt of a batch rather than acceptance of its substantive findings.

## 2 — Map onto independent-agent relay

| Batch practice | Relay failure caught, and limits |
|---|---|
| Shared copybook / schema version | Wrong field interpreted as runner rather than addressee. Makes attribution errors detectable as schema errors; cannot establish who actually ran the work. Include four distinct fields. |
| Header/trailer, record count, manifest | Truncated/partially lost file or missing member; not a wholly lost file if neither party retains an expectation. |
| Arithmetic hash total and count | Some edited-file cases. NONE for edits outside selected totals, canceling changes, or forged/recomputed totals. Replace with exact byte lengths and SHA-256 per member, independently anchored to the sender's expected digest. |
| Record type, transaction identifier and matching trailer | Wrong-order return when the stated order identifier/revision or reply-to differs from the expected one. A well-formed but substantively wrong answer requires independent review. |
| Sequence and acknowledgement journal | A lost whole file, or an order with no file, can become pending/unacknowledged against a durable sender record or gap. NONE if there is no surviving independent expectation. Silence alone cannot distinguish lost, delayed or never sent. |
| Checkpoint/restart | Partly completed work or interrupted transfer; retain last validated immutable order/revision, last acknowledged packet, finished steps and next pending step. Never mark a checkpoint as a completed order. |
| Sender/receiver code | Wrong runner named: may flag an inconsistent claimed code; NONE for authentic identity without evidence beyond self-report. An operator filing the artifact is not thereby the runner. |

[R] Counterexample to traditional arithmetic totals: identifiers 100 and 200 have hash total 300, as do 101 and 199. Both lists have two records and the same sum. Likewise reordering leaves the control totals unchanged. This is why a traditional batch “hash” must not be called a cryptographic digest.

## 3 — Exact non-decimal values

[C] IBM describes COBOL numeric data in terms of decimal digit positions [S14, SNIPPET]. [R] Decimal fields can represent finite decimal fractions exactly within their precision; they cannot represent 1/3 as a finite decimal value. The mathematically exact representation is an integer numerator and nonzero integer denominator kept as a pair, not the result of a DIVIDE.

[C] Historical interchange precedent independent of COBOL: TIFF 6.0 (3 June 1992), §2, Types, printed p.15 [S9], defines RATIONAL as “Two LONGs: the first represents the numerator of a fraction; the second, the denominator.” The same section defines LONG as a 32-bit unsigned integer. It also defines signed rational values on p.16. The value-offset mechanism can reference the rational bytes elsewhere in the file, rather than place them in the directory entry. This demonstrates both exact bounded rational interchange and indirection, but not a COBOL fraction-matrix standard.

[R] Store (1,3), not 0.333333. Addition preserves exactness with (a*d+b*c,b*d) for a/b+c/d, reducing by the greatest common divisor; multiplication uses (a*c,b*d). Reduction and arithmetic must fit intermediate widths. A finite decimal rounding is a separate derived rendering, never the authoritative value.

Historical COBOL-specific deployed rational-pair convention: **NONE_FOUND** in the sources searched. The owner's report of using a matrix of fractions is an observation of her own implementation; the external search did not independently locate that implementation. Not evidence of absence. A 2001 textbook search hit describes integer-fraction exercises in a transition from COBOL to object-oriented languages; it is not proof of operational COBOL rational interchange and is excluded from the positive evidence.

## 4 — What batch controls did not solve

- Authenticity and adversarial tampering: need independent digest anchors, trusted keys/signatures when available, separate authentication basis. In-band checks alone can be replaced.
- Delivery vs work vs closure: ACK of bytes is not proof of execution or accepted evidence. Explicit order state, missing-value rules and owner decision authority.
- Independence: record shared inputs, tools, sources and exposure to other findings; commit findings before release. No independence count based on names alone.
- Meaning: matching schema and codes do not prove two systems mean the same thing, or that a conclusion follows. Retain unresolved differences; use WO-CORR's existing T1–T5 triage after the independent phase.
- Recovery: a restart may repeat external effects unless outputs have durable IDs and idempotent commit rules. A missing checkpoint can still mean work was lost.
- Version consistency: retain the exact original order, copybook and reference table; code/index with no version is ambiguous when the table changes.
- Human relay constraints: buffer locally, use one downloadable packet, exchange receipts during normal available contact, and do not infer work time or failure from delays.

## 5 — Fraction matrix and reference-table precedent

Owner's reported practice: a matrix of fractions transcribed into COBOL, with records referring to entries rather than embedding the values.

**Established mechanism [C]:**

1. IBM System/360 OS COBOL Language (November 1968), Data Division, printed p.55, Subscripting [S10]: “A subscript is a positive nonzero integer whose value determines to which element a reference is being made within a table or list.” An OCCURS group may contain several elementary fields. This supplies the positional addressing mechanism.
2. DEC VAX-11 COBOL-74 User's Guide, Figure 5-20, pp.5-21–5-23 [S11], shows transcribed federal tax tables with stored entries redefined as structured tables and example lookup logic: “SEARCH SINGLES-TABLE VARYING IND-2 AT END GO TO TABLE-2-ERROR”. Those are tax tables, not rational pairs; they demonstrate historical structured reference values and explicit failure paths.
3. COBOL indexed/relative files offer external lookup storage. IBM Enterprise COBOL, Random access mode [S12, SNIPPET], documents accessing a relative record by the number in the RELATIVE KEY item and: “If the file does not contain such a record, the INVALID KEY condition exists”. This is a file-based alternative, not an in-memory OCCURS table.
4. TIFF rational pair plus referenced value offset [S9] is an independent historical analogue of exact rational storage and referencing.

**Names [R]:** reference table, lookup table, code table for values identified by symbolic codes; positional lookup/direct subscripting for occurrence numbers; relative-record-key lookup when the table is a relative file. The proposed combination can be called a *versioned rational reference table*. That combined name is descriptive, not a claim of a recognized historical standard.

**Exact fraction-table-as-COBOL-practice external citation: NONE_FOUND.** The component practices are documented; the composition is supported as a feasible design, and the owner's own experience reports an implementation. No source was found that independently documents a deployed COBOL batch record carrying a fraction table index into a numerator/denominator OCCURS matrix.

Searches for steps 3 and 5 (performed):
- COBOL fraction numerator denominator rational arithmetic program COBOL lookup table fractions
- COBOL "numerator" "denominator" "OCCURS" fraction table
- COBOL "fraction table" numerator denominator lookup
- COBOL rational arithmetic fractions numerator denominator COBOL program Rosetta code rational arithmetic
- COBOL exact fractions "numerator" "denominator" COBOL rational number implementation
- COBOL table lookup code table record code lookup IBM COBOL SEARCH
- COBOL OCCURS table subscript reference IBM table elements lookup index
- COBOL lookup table code input record COBOL table search example department code IBM lookup table
- TIFF 6.0 RATIONAL two LONGs numerator denominator 1992 specification
- site:ibm.com COBOL relative files record relative key record number random access file status 23

## 6 — Record layout (PROPOSED, not compiled)

Fixed 1,000-entry table; each entry holds a signed numerator magnitude and positive unsigned denominator, and a separate status. The pointer record carries the exact table payload SHA-256 plus a one-based occurrence number. PIC X fields in the transport layout deliberately admit spaces when unavailable; validate digits before making them numeric. No compiler-native USAGE INDEX or binary pointer is sent.

```cobol
       01  FRACTION-TABLE.
           05 FT-ENTRY OCCURS 1000 TIMES.
              10 FT-STATUS          PIC X(14).
              10 FT-SIGN            PIC X.
              10 FT-NUM-RAW         PIC X(8).
              10 FT-DEN-RAW         PIC X(8).

       01  FRACTION-REFERENCE.
           05 FR-TYPE               PIC X.
           05 FR-SCHEMA             PIC 9(2).
           05 FR-TABLE-SHA256       PIC X(64).
           05 FR-STATUS             PIC X(14).
           05 FR-SLOT-RAW           PIC X(4).

       01  LOOKUP-WORK.
           05 WS-SLOT               PIC 9(4).
           05 WS-NUM                PIC S9(8).
           05 WS-DEN                PIC 9(8).
           05 WS-RESULT-STATUS      PIC X(14).
           05 WS-ERROR              PIC X(24).
           05 WS-TEMP-NUM           PIC S9(17).
           05 WS-TEMP-DEN           PIC 9(16).
```

**Wire contract:**

- Table is 31 characters per occurrence; 31,000 characters total. Pointer is 85 characters. Specify ASCII encoding, no record delimiters in the hashed payload, no trailing whitespace removal. Use text encoding conversion explicitly on an EBCDIC host, and hash the canonical wire bytes, before interpreting. SHA-256 is provided by an external offline tool, not presumed built into COBOL.
- FR-TYPE = F, FR-SCHEMA = 01. FR-TABLE-SHA256 names the full canonical 31,000-byte table payload, not a self-referential digest. Table digest and schema are also pinned in the work order or separately received sender manifest. Never use a mutable “current table” for historical references.
- Allowed value states (space-padded to 14): PRESENT, MISSING, BLOCKED, UNKNOWN, NOT_APPLICABLE. If not PRESENT, numeric/sign/slot fields are spaces; value not read. For a PRESENT reference FR-SLOT-RAW must be four ASCII digits representing 0001 through 1000. Reject 0000 and any value outside range, never index the array until validation succeeds.
- FT-STATUS=PRESENT requires sign '+' or '-', exactly eight digits of magnitude and denominator, denominator 1–99,999,999; validate before moving to numeric fields. Numerator can be zero; canonical zero is +00000000 / 00000001. An unavailable value is not that record. Reject malformed fields and set value status UNKNOWN plus distinct error, e.g. INVALID_RECORD.
- Missing table: MISSING (not supplied) or BLOCKED (access attempted and refused); digest mismatch: UNKNOWN plus TABLE_MISMATCH, do not consult it. A valid pointer to an unpopulated slot returns MISSING. For a valid entry with declared nonpresent status, propagate that status unchanged. No conversion of absent entry to zero; clear previous lookup result and return status on every lookup. Bounds check even if compiler runtime range-checking is enabled.
- Example positional matrix: with a fixed schema defining 100 columns, row r and column c map to slot (r-1)*100+c. Bounds 1≤r≤10 and 1≤c≤100. A later matrix with changed ordering requires a new digest, not silent reindexing.
- Optional file-backed implementation: use a relative record file of the FT-ENTRY structure, validate the FR-SLOT and set a RELATIVE KEY, issue random READ and handle INVALID KEY and FILE STATUS; absent entry maps to MISSING, other I/O failures to BLOCKED/UNKNOWN with diagnostic. Identity of the exact table is still mandatory.

**Known-answer fixtures [R]:** illustrative table entries; no hash invented for this incomplete specimen.

| Slot | Status | Sign | Numerator raw | Denominator raw | Expected lookup |
|---|---|---|---|---|---|
| 0001 | PRESENT | + | 00000001 | 00000003 | 1/3 exactly |
| 0002 | PRESENT | + | 00000001 | 00000006 | 1/6 exactly |
| 0003 | PRESENT | + | 00000000 | 00000001 | 0 exactly, valid |
| 0004 | MISSING | spaces | spaces | spaces | MISSING, no value |
| 0005 | PRESENT | − (wire ASCII '-') | 00000002 | 00000003 | −2/3 exactly |
| 0006 | PRESENT | + | 00000001 | 00000000 | UNKNOWN / INVALID_RECORD |
| 1001 | NOT_APPLICABLE (not a table row) | — | — | — | Out-of-bounds reference rejected; UNKNOWN / INVALID_SLOT |
| 0001 with wrong digest | — | — | — | — | UNKNOWN / TABLE_MISMATCH |

**What is exact and where it overflows [R]:**

- All rationals whose reduced numerator magnitude and positive denominator are at most 99,999,999 fit. The unreduced pair is also exact if both fit; canonical reduction can be imposed if identity/equality of values matters. Preserve original pair separately if transcription itself is evidence; 2/6 and 1/3 equal as values, not as record bytes.
- Maximum multiplication of two such unsigned magnitudes is 9,999,999,800,000,001 (16 digits); maximum same-sign sum of two cross-products is 19,999,999,600,000,002 (17 digits). Both verified with Python integer arithmetic. Therefore these working fields suffice for one addition or multiplication of two stored pairs, assuming dialect intermediate arithmetic precision supports them and signs are handled. Intermediate and final fields must be checked; the reduced result may still exceed the eight-digit storage width. Example: 1/99,999,999 × 1/99,999,998 does not fit the table because its denominator needs 16 digits. Repeated chaining is not arbitrary-precision arithmetic.
- Recomputed with Python stdlib Fraction: 1/3 + 1/6 = 1/2 exactly. No division to finite decimal needed. Decimal rendering alone loses exactness.
- Use checked arithmetic and explicit overflow results; never truncate a MOVE into the narrower entry or turn failure into 0. IBM documents ON SIZE ERROR and its runtime prerequisites [S13, SNIPPET]; it does not make all truncating data moves safe. On overflow, return UNKNOWN plus OVERFLOW, or a separate wider representation explicitly agreed by schema. Do not mark PRESENT with a rounded fraction.
- The table can name only 1,000 entries. It does not represent all rationals. The exact representation also depends on a shared schema and identical table version; the pointer alone has no meaning.

This construction is the same correspondence principle as a work-order ID bound to a specific version of its contents: carry a stable reference, resolve against immutable shared context, refuse if that context is absent or inconsistent.

## Source register / read depths

[S1] IBM, Enterprise COBOL for z/OS 6.4 Language Reference, COPY statement, PDF p.716. SECTION. [PDF](https://publibfp.dhe.ibm.com/epubs/pdf/igy6lr40.pdf#page=716).

[S2] Nacha, ACH Guide for Developers, ACH File Overview, Record Sequence. SECTION (lines 31–58 retrieved). [Source](https://achdevguide.nacha.org/ach-file-overview).

[S3] Nacha, ACH File Details, File Control, Company/Batch Control, Entry Detail and Addenda. SECTION (lines 79–81, 109–114, 129–153 retrieved). [Source](https://achdevguide.nacha.org/ach-file-details).

[S4] IBM, System/360 Operating System: Tape Labels, Release 21, GC28-6680-5, April 1973, Block Count section. SECTION (archival scan, lines 964–968, 998–1011, 2172–2178, 2202–2215 retrieved). [PDF](https://bitsavers.trailing-edge.com/pdf/ibm/360/os/R21.0_Mar72/GC28-6680-5_OS_Tape_Labels_Rel_21_Apr73.pdf#page=63).

[S5] IBM, Transaction Set Envelope, X12 control-number monitoring. SNIPPET (search index retrieved relevant passage; direct page open BLOCKED by retrieval tool). [Source](https://www.ibm.com/docs/en/b2bis?topic=envelopes-transaction-set-envelope).

[S6] IBM Enterprise COBOL for z/OS 6.3, Setting checkpoints. FULL_TEXT (short documentation page). [Source](https://www.ibm.com/docs/en/cobol-zos/6.3.0?topic=checkpointrestart-setting-checkpoints).

[S7] CDC 3300 COBOL Master, February 1969, LIBRARY section. SECTION. [Archival PDF](https://bitsavers.trailing-edge.com/pdf/cdc/3x00/24bit/master/60229400_3300_COBOL_MASTER_Feb69.pdf#page=195).

[S8] IBM webMethods eStandards, Generating Acknowledgments, TA1. SNIPPET (direct page open BLOCKED by retrieval tool). [Source](https://www.ibm.com/docs/en/webmethods-estandards?topic=module-generating-acknowledgments).

[S9] Aldus, TIFF Revision 6.0, final 3 June 1992, §2 pp.14–16, IFD Entry, Types/Value Offset. SECTION. [PDF](https://pdfa.org/wp-content/uploads/2020/07/TIFF6.pdf#page=15).

[S10] IBM System/360 Operating System: COBOL Language, C28-6516-8, November 1968, Data Division, p.55, Subscripting. SECTION. [Archival PDF](https://www.bitsavers.org/pdf/ibm/360/os/cobol/C28-6516-8_OS_COBOL_Language_196811.pdf#page=55).

[S11] Digital Equipment Corporation, VAX-11 COBOL-74 User's Guide, AA-C966A-TE, figure 5-20, Table Handling. SECTION. [Archival PDF](https://bitsavers.trailing-edge.com/www.computer.museum.uq.edu.au/pdf/AA-C966A-TE%20VAX-11%20COBOL-74%20User%27s%20Guide.pdf#page=137).

[S12] IBM Enterprise COBOL for z/OS 6.4, Random access mode, relative files. SNIPPET (direct page open BLOCKED by retrieval tool). [Source](https://www.ibm.com/docs/en/cobol-zos/6.4.0?topic=statement-random-access-mode).

[S13] IBM Enterprise COBOL for z/OS 6.4, Handling errors in arithmetic operations. SNIPPET (direct page open BLOCKED by retrieval tool). [Source](https://www.ibm.com/docs/en/cobol-zos/6.4.0?topic=errors-handling-in-arithmetic-operations).

[S14] IBM Enterprise COBOL for z/OS 6.3, Working with numbers and arithmetic. SNIPPET (search result only). [Source](https://www.ibm.com/docs/en/cobol-zos/6.3.0?topic=program-working-numbers-arithmetic).

## Not checked [NC]

No clone, repository changes, posts, pushes, commits, or other runner's return read. No COBOL compiler available here (cobc not found); layout is proposed and not compiled or tested on IBM, GnuCOBOL, Android or iOS. Arithmetic bounds and example computed with Python integers/Fraction; no complete table fixture or interoperable file tested. Full volumes of historical manuals not read; no attempt to reconstruct the owner's original code. No independent evidence for the specific deployed COBOL fraction-index convention. Source passages are linked with depth; five IBM web pages are cited only at snippet depth, four after failed direct opens.
