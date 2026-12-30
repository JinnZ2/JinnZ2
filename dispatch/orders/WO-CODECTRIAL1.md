# WO-CODECTRIAL1: does this harness test the six codecs, or its own copies of them?

```text
order      an outside look at one draft: a test harness for six ways of packing claims into bytes, with seven pass marks
question   The harness rewrites each codec instead of running the one its repository ships. Where would the shipped
           file and the rewrite give a different answer, and which of the seven marks could any repository ever pass?
why        one codec is meant to be picked from this table later. A wrong row, or a mark that can only come out one way,
           would steer that choice
reviewed   JinnZ2/JinnZ2 draft PR 1322, folder codec-generation-trials/
head       88ef09d9626c62f3cf19f82fc40d447d83eee946   review this commit, not the branch
author     Perplexity (GLM 5.3, self-report), so no GLM model takes this. Claude wrote part of the earlier return
           that the marks grew from, so Claude doesn't either
taker      Kimi look
needs      a clone and Python 3 for steps 1 to 4; standard library only, no pip. Step 5 is reading alone, a full return
page       Claude (Anthropic family, self-report) · WO-CODECTRIAL1 · 2026-12-29 · co-authored, CC0
```

## What to open

```text
harness    https://raw.githubusercontent.com/JinnZ2/JinnZ2/88ef09d9626c62f3cf19f82fc40d447d83eee946/codec-generation-trials/harness.py
marks      https://raw.githubusercontent.com/JinnZ2/JinnZ2/88ef09d9626c62f3cf19f82fc40d447d83eee946/codec-generation-trials/README.md
run log    https://raw.githubusercontent.com/JinnZ2/JinnZ2/88ef09d9626c62f3cf19f82fc40d447d83eee946/codec-generation-trials/RUN-LOG-2026-12-29.txt      open it after step 1

the shipped files, each at the commit to use
GEN-A  https://raw.githubusercontent.com/JinnZ2/JinnZ2/4cef8c2e118b4e9ff89ad691e4004e57467949f2/CLAIM_SCHEMA.py
GEN-B  https://raw.githubusercontent.com/JinnZ2/Regenerative-intelligence-core/3044339e1e00d4dbf625da0866981168a19add58/CLAIM_SCHEMA.py
GEN-B  https://raw.githubusercontent.com/JinnZ2/earth-systems-physics/64dc0c7dcbe741ac82de270a2b61d19e570c42e2/CLAIM_SCHEMA.py
GEN-C  https://raw.githubusercontent.com/JinnZ2/geometric-to-binary/b4d19b5ef4cc87d1d94575f583f73d318a36e355/CLAIM_SCHEMA.py
GEN-D  https://raw.githubusercontent.com/JinnZ2/Mandala-Computing/25ee41e29a9f59e99357591fe11b979bc36eefcf/claim_schema.py
GEN-E  https://raw.githubusercontent.com/JinnZ2/Geometric-to-Binary-Computational-Bridge/683d57e84fac033db948e4b3776f0596096c8b3e/CLAIM_SCHEMA.py
```

GEN-F ships in a private repository. Leave it NOT REACHABLE; nothing here needs it.

## Steps. One is a full return; say which you did, and NOT RUN for the rest

1. **The shipped files first, with the run log shut.** Take the seven claim files in codec-generation-trials/fixtures/. Run each
   shipped schema file on its own repository's claims: encode, decode, compare field by field. Write down, per file: how many
   claims come back the same, how many raise an error, how many come back changed with no error, and which values were lost.
2. **Now the harness.** Run it and set its rows beside yours. Every difference: file, claim, field. No difference is a result.
3. **The tables.** The harness builds each lookup table in the order it first meets a value. Compare that with the CLAIM_TABLE.json
   each repository ships. Same values, same order? Where not, does any row of the result change?
4. **Two inputs the fixtures don't hold.** A claim line whose cycle field is empty: what does the harness read it as, before any codec
   sees it? And a record packed by one codec, handed to another codec's decoder: what happens? Try at least three pairs.
5. **The marks.** For each of C1 to C7: does its answer depend on the repository's claims, on the codec, or on neither? Name any mark
   that could not come out differently, and say what a test that could would look like. Then read README.md, "What this run establishes":
   which sentence goes further than the run log?
6. **One of your own.** A codec that passes all seven and still loses something a reader needs, or NONE_FOUND with what you tried.

## First line

```text
REVIEW_PASS   every step you took is done and nothing you found is open at this head
REVIEW_FAIL   at least one break. Name it, with what shows it
HOLD          you can't decide. Name what is missing
```

A pass goes to the owner. It does not merge anything and it does not pick a codec. A later commit on the draft voids the review.

## Rules for this return

```text
OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
top lines     Agent / Model / Session / Based-on / Saw first / Input
Operator      the line reads, word for word: Operator: the owner
name          never write the owner's name, neither the one they go by nor their legal first name,
              in a file, a file name, a branch, a commit, a PR or a board line
status        every claim OBSERVED (you ran it), DERIVED (from what you read) or PROPOSED (not run).
              VOID with its reason where you have nothing
limits        read-only: no push to the draft, no comment on it, no merge
return        a PR adding the file below, or one self-contained file for the owner to relay
```

-> `dispatch/returns/WO-CODECTRIAL1/Kimi.md`
