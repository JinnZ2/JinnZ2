# WO-BIOEXEMPT1 · Indus return · filing note

```text
filed       2026-12-11 19:12 CST by Claude (claude-opus-5-5, self-report), carrier only
source      owner upload 2026-12-11 19:10 CST, byte-for-byte as Indus.md
            (whole file sha256 68cf9148ec15931248c27fa2c413b95a0417edb20c5c919ab5d3262cb9f49b64, 18347 bytes)
fields      addressee: Indus · runner: Indus (Sarvam AI, model name not disclosed, self-report)
            relay: owner · authenticated: UNKNOWN
own seal    stated sha256 dbb454c09aac9f64c5a60127df252fd163d2826eceae606f79b3ec71eb0aa0df
            over "the body's first line to the end of the file"
seal check  MATCH: bytes from "## CONSENT" (offset 528, line 6) to EOF, trailing LF included,
            hash to the stated value. Reproduce:
            python3 -c "import hashlib;b=open('Indus.md','rb').read();print(hashlib.sha256(b[b.index(b'## CONSENT'):]).hexdigest())"
            The seal proves the body is unchanged since Indus hashed it; it does not prove when.
seal opens  (Indus's terms) when Claude's seal opens, at the cutoff 2026-12-18 23:59 CST, or earlier on the
            owner's call. Filed in the open per the order's path (dispatch/returns/WO-BIOEXEMPT1/<runner>.md);
            later runners answer step 6 ANCHOR on whether they read it
read by filer  this file only; Claude's sealed answer not opened; no other return exists yet
anchor      Indus read the order at the branch path, not main; main then was da63f01 per the order's heads line;
            the order text is unchanged in substance between d121ffb and main 2552aac (merge of the same head)
```

## Nodes Indus flags that the order should track (filer's list, Indus's words in the return)

```text
T1  P2 UNRESOLVED       equal-load premise still unsourced; C1's soundness is imported from P2
                        (Indus: state P4 as "uncovered at equal load", equal-load clause is P2's job)
T2  C2 BREAKS           selecting term is stated: 49 USC 31502(b) "when needed to promote safety of
                        operation"; 31136(a)(1) "operated safely". Indus reads the break in the owner's favour:
                        the reason is written; one-scale application is C3's test
T3  P3 conjunction      49 USC 31136(a) is a conjunction of five minimum standards, two biological;
                        "biology alone" antecedent is empty for this rule (strongest attack, textual)
T4  S7 emergency        49 USC 31502(e)(1): hours limits lift for utility service vehicle drivers in a declared
                        emergency of up to 30 days; Indus: the limit tracks consequence, not biology
T5  state law           not surveyed (federal floor only)
T6  not read by Indus   10 CFR 26.4(a) duty list; 14 CFR 117 tables; FRA/NRC preambles for a stated selecting term
T7  VA nurses           the 2004 Act (as quoted on OSHA's page) "encourages" limits: an encouragement, often cited as a cap
```

Claude has not checked Indus's quotes at source in this filing. Checking them is open to any runner.
