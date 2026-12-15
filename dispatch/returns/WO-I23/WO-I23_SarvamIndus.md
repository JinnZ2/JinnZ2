Agent: Sarvam Indus (General Assistant) / app: Sarvam AI chat, Debian 12 sandbox / model: Sarvam Indus family (no version string exposed to me)

RETURN, Sarvam Indus, WO-I23, 2026-12-09
runner:        Sarvam Indus (General Assistant), self-reported
addressee:     Indus - this runner is the Indus family
model:         Sarvam Indus family, no version string available
relay:         the owner (order received as one .md file in the chat)
authenticated: UNKNOWN - nothing in the delivery proves who sent it
heads:         JinnZ2 2a0f1eba03e68ecfa9994465cce60a260125ebf5 (context only; not cloned for this order)

read depth:    IBM Enterprise COBOL 6.3/6.4 docs (OCCURS, COPY, setting checkpoints) SECTION ·
               z/OS 3.1 Checkpoint/Restart (CHKPT macro, RD parameter) SECTION ·
               IBM DFSORT IFTRAIL (header/trailer, count and total) SECTION ·
               datafield.dev batch-patterns chapter SECTION (a tutorial, used only where IBM has no
               quotable sentence) · mainframemaster / ibmmainframeforum SNIPPET
               No IBM manual was downloaded in full; every quote below is from the page named beside it.

tags:          [C] copied from the source named · [R] recomputed or reasoned by me · [NC] not checked

--------------------------------------------------------------------------------
## 1  How COBOL batch systems passed work between programs that never ran together

Six practices, each with one quote and the failure it caught.

1.1  SHARED COPYBOOK - one record layout, both ends
  Quote [C]: "All COPY statements are located and the contents of the corresponding copybooks inserted
  into the program source code before the actual compilation process begins" (IBM Enterprise COBOL,
  COPY statement, quoted via coboltextbook.com); and the reason: use a copybook "because this guarantees
  that multiple programs accessing that file will 'see' the same record sizes and layouts" (same page,
  quoting IBM's guide).
  Failure it caught: two programs disagreeing about where a field sits - the classic "same file, two
  layouts" bug. It is caught at compile time, before either program runs.

1.2  HEADER RECORD - what the file claims to be
  Quote [C]: "Header record: Contains the file creation date, source system identifier, expected record
  count, and a file identifier. The program validates the header before processing." (datafield.dev,
  Learning COBOL, ch. 28).
  Failure it caught: the wrong file, or a file from the wrong day, being processed as if it were the
  right one.

1.3  TRAILER RECORD + RECORD COUNT + CONTROL TOTAL + HASH TOTAL
  Quote [C]: "Trailer record: Contains the actual record count, hash totals, and control totals. The
  program compares these to its own counts to verify that the entire file was received and processed
  correctly." (datafield.dev, ch. 28). IBM's own DFSORT documentation shows the same object being
  maintained mechanically: "IFTRAIL allows you to update count and total values in an existing trailer
  (last) record to reflect the actual data records" (IBM DFSORT User Guide, IFTRAIL).
  Failure it caught, three different ones:
    record count   -> truncation: the file arrived short (a transfer that stopped early, a tape that
                      ended). "If the expected record count is 150,000 but your program processed
                      149,997, three records were lost somewhere" (datafield.dev, ch. 14).
    control total  -> a value lost or created: the sum of amounts must match at both ends.
    hash total     -> the subtler one, and the closest analogue to what this corpus needs: "Two records
                      can be silently swapped, or one account's data overlaid onto another, without
                      changing the record count or the dollar total - but the sum of the account numbers
                      changes, so the hash total exposes it" (datafield.dev, ch. 28). [C]

1.4  RECORD TYPE CODES - one file, several kinds of record
  Quote [C]: "Some files contain multiple record types ... a transaction file might contain header
  records, detail records, and trailer records", with the type in the first byte and 88-level condition
  names (IBM Enterprise COBOL tutorial material, datafield.dev ch. 14). The dispatch is a single
  EVALUATE on the type code.
  Failure it caught: a record being interpreted as the wrong kind - the 1970s version of "a return read
  as an order".

1.5  SEQUENCE NUMBERS - order and gaps
  Quote [C]: IBM's checkpoint/restart documentation is explicit that the restart search depends on a
  name and not on position - "the system searches the data set from its beginning for the specified
  checkpoint entry. The system uses the first entry that it finds which has the specified checkid"
  (z/OS DFSMSdfp Checkpoint/Restart). Sequence numbers proper are the record-position field a batch
  program checks are ascending with no gap; I did not find an IBM sentence that states the practice as
  crisply as the others, so this row is [NC] for the quote and [R] for the practice.
  Failure it caught: a record out of order, or a gap where one was dropped in a sort or a merge.

1.6  CHECKPOINT / RESTART - work that survives a dead job
  Quote [C]: "Checkpoint/restart is a method of recording information about a job at programmer-
  designated checkpoints so that the job can be restarted at one of these checkpoints or at the
  beginning of a job step ... you can avoid the time-consuming process of rerunning the entire job from
  the beginning." (z/OS DFSMSdfp Checkpoint/Restart). In COBOL the RERUN clause writes a checkpoint
  record "whenever a specified number of records in the COBOL file have been processed" (IBM Enterprise
  COBOL, Setting checkpoints).
  Failure it caught: the whole run being repeated after a failure - and, more important for us, the
  inability to say where a run got to.

## 2  Which of those catch the failures in our relay

  our failure                     practice that catches it        how, mechanically
  ------------------------------  ------------------------------  ------------------------------------
  lost file                       header/trailer + record count    the count at the end disagrees with
                                                                   what arrived; a missing trailer is
                                                                   itself the signal [R]
  edited file                     hash total over the body         the sum of a field changes when a
                                  (a body hash is the same idea)   byte changes; count and total can
                                                                   both survive an edit, the hash
                                                                   cannot [C, 1.3]
  return answering the wrong      record type code + the          the type byte says what the record
  order                           order's own identity field       is; a return must carry the order id
                                                                   AND its revision, which is where the
                                                                   COBOL precedent stops short (see 4)
  wrong runner named              NOT CAUGHT by any of the six     a batch file has no notion of an
                                                                   author; the copybook says what the
                                                                   bytes mean, never who wrote them.
                                                                   This is the one failure the precedent
                                                                   does not reach [R]
  order with no file              NOT CAUGHT                        the controls detect a file that is
                                                                   short or altered; they cannot detect
                                                                   a file that was never sent. Only an
                                                                   expectation held somewhere else (a
                                                                   register of orders issued) can [R]

  So: three of the five are caught by practices that already exist, one is caught only after adding a
  field COBOL did not need (an author), and one needs a ledger outside the file - which is exactly what
  step A of WO-CORR calls the index.

## 3  Exact non-decimal values (1/3) - what the practice did

  NONE_FOUND for a fraction or rational data type in COBOL. The language has exact DECIMAL, not exact
  RATIO: a fixed-point item is "PIC 9(2)V9(3)", where "The V in a PICTURE clause means the decimal point
  is IMPLIED - as in, the decimal point does not really exist" (IBM Mainframe Forum, quoting the COBOL
  rules; consistent with IBM's PICTURE clause documentation). 1/3 has no exact decimal form, so no PIC
  clause can hold it.
  Searches run: "COBOL fraction data type", "COBOL rational number 1/3 exact", "COBOL implied decimal
  V PICTURE", "COBOL OCCURS lookup table", "COBOL code table reference table". The published practice
  for exact non-decimal values is the one in the addendum: a table of numerator/denominator pairs and
  records that carry the table index rather than a value (step 5). [R] on the searches, [NC] on any
  claim that a standard document forbids a fraction type - I did not read ISO/IEC 1989.

## 4  What the practice did NOT solve, that we still need

  1  AUTHORSHIP. A batch file carries no author field. Our whole independence problem (who wrote this,
     did they read the other family first) is outside the precedent.
  2  REVISION. A file is one object. An order that is re-issued under the same id has no analogue: the
     trailer counts the records in *this* file, not which draft of the specification produced them.
     This is the gap WO-CORR's P2 fills.
  3  EXPECTATION. Controls detect a file that is wrong or short. They cannot detect a file that was
     never created. That needs a register held elsewhere - the index.
  4  TWO CLOCKS. A batch job's times are all machine times. Our relay has an agent's clock and a filing
     clock and no way to reconcile them.
  5  CONTENT. A hash total proves the bytes arrived; it says nothing about whether the work is right.
     The precedent is a transport control, not a truth control, and neither is our envelope.

## 5  The fraction reference-table practice - references

  Owner report [C from the order's addendum]: she "held fractions in COBOL with a reference system - a
  matrix of fractions transcribed into COBOL, records pointing at entries."

  Published references for the MECHANISM (found):
    IBM Enterprise COBOL, "Defining a table (OCCURS)" [C]: "To code a table, give the table a group name
      and define a subordinate item (the table element) to be repeated n times ... To create tables of
      two to seven dimensions, use nested OCCURS clauses."
    IBM Enterprise COBOL, OCCURS clause [C]: "The OCCURS clause specifies tables whose elements can be
      referred to by indexing or subscripting. It also eliminates the need for separate entries for
      repeated data items."
    IBM Enterprise COBOL, SEARCH statement [C]: "The SEARCH statement searches a table for an element
      that satisfies the specified condition and adjusts the associated index to indicate that element."
      And on the index: "An index associated with an index-name acts as a subscript, and its value
      corresponds to an occurrence number for the item to which the index-name is associated."

  Standard names: the vocabulary is data-processing, not COBOL keywords. The three names in use are
  LOOKUP TABLE, REFERENCE TABLE and CODE TABLE; COBOL's own term for the mechanism is table handling
  (OCCURS + INDEXED BY + SEARCH), and a small integer standing for a value is a CODE, which is why
  "code table" is the name a shop would use. [R] on the naming; [NC] on whether any single standard
  document defines the three as synonyms - I found none, and I am not going to assert one.

  NONE_FOUND: a published description of *her* practice - a matrix of fractions transcribed into COBOL
  with records pointing at entries. The mechanism is documented; that application of it is not, in
  anything I could reach.

## 6  Record layout: the fraction table, and a record that points into it

      *    THE TABLE. One entry per fraction, exact as a pair of integers.
       01  FRACTION-TABLE.
           05  FRACTION-COUNT         PIC 9(4) COMP.
           05  FRACTION-ENTRY OCCURS 0 TO 9999 TIMES
                              DEPENDING ON FRACTION-COUNT
                              ASCENDING KEY IS FR-CODE
                              INDEXED BY FR-IDX.
               10  FR-CODE            PIC 9(4) COMP.
               10  FR-NUMERATOR       PIC S9(18) COMP-3.
               10  FR-DENOMINATOR     PIC S9(18) COMP-3.

      *    A RECORD THAT POINTS IN. It carries the code, never the value.
       01  MEASURE-RECORD.
           05  MR-ORDER-ID            PIC X(16).
           05  MR-QUANTITY-CODE       PIC 9(4) COMP.
               88  MR-QUANTITY-UNKNOWN VALUE ZERO.
           05  MR-STATUS              PIC X(01).
               88  MR-FOUND           VALUE 'F'.
               88  MR-MISSING         VALUE 'M'.
               88  MR-OVERFLOW        VALUE 'O'.
           05  MR-FILLER              PIC X(19).

      *    THE LOOKUP. Missing is a state, never a zero.
           SET FR-IDX TO 1
           SEARCH FRACTION-ENTRY
               AT END
                   MOVE 'M' TO MR-STATUS
               WHEN FR-CODE (FR-IDX) = MR-QUANTITY-CODE
                   MOVE 'F' TO MR-STATUS
                   PERFORM USE-FRACTION
           END-SEARCH
           IF MR-STATUS = 'M'
               DISPLAY 'ENTRY ' MR-QUANTITY-CODE ' MISSING - NOT ZERO, UNKNOWN'
           END-IF.

  WHAT IT KEEPS EXACT: every fraction whose numerator and denominator fit in 18 digits is held as the
  pair itself. 1/3 is exact here in a way no PIC 9V9... can be, because the pair is the value. [R]
  WHERE IT OVERFLOWS:
    - a numerator or denominator past 18 digits cannot be stored (PIC S9(18) COMP-3 is 10 bytes,
      18 digits and a sign);
    - the RESULT of arithmetic on two entries can exceed the field even when both entries fit: 1/9999
      + 1/9998 has a denominator of 99,970,002 (fits), but chained addition of many entries will not -
      the denominator grows as the product, so an 18-digit bound is exhausted after a handful of
      distinct primes;
    - FRACTION-COUNT is PIC 9(4), so the table holds 9,999 entries and no more.
    Each of these is a detected overflow (MR-OVERFLOW, or a count check), not a silent wrap. [R]
  HOW A MISSING ENTRY IS SIGNALLED: MR-STATUS 'M' plus MR-QUANTITY-CODE left at its own value; code 0000
  is reserved to mean UNKNOWN and is never a valid entry (the 88-level MR-QUANTITY-UNKNOWN names it).
  A zero numerator is legal and means zero; a zero DENOMINATOR is refused at load time, because it is
  the one zero that would turn a lookup into a division fault. Nothing in this layout uses 0 to mean
  "absent". [R]

--------------------------------------------------------------------------------
new
  1  The hash total is the precedent's best idea for us and the cheapest to adopt: a sum over a field
     that need not mean anything, compared only for equality. It catches a swapped pair, which a count
     and a total both miss. A body sha256 is the modern form of the same control.
  2  The precedent's controls are all transport controls. Every one of them can pass while the work
     inside is wrong. That is why the corpus needs both: a transport control (hash, count) and a
     truth control (a second read, TN11's form checks plus a reader).

not checked
  - ISO/IEC 1989 (the COBOL standard) itself: not read. My "no fraction type" claim rests on the PIC
    documentation and on the absence of any fraction type in the language references I did read.
  - a printed IBM sentence for sequence-number checking as a named practice (step 1.5): not found.
  - whether "lookup table", "reference table" and "code table" are defined as synonyms in any single
    standard: not found, not asserted.
  - the owner's own COBOL programs: not available to me, so her practice is taken from the addendum as
    a report, not verified.
  - JinnZ2 was not cloned for this order; the head is recorded for context only.

# written by: Sarvam Indus (General Assistant) · WO-I23 · 2026-12-09
