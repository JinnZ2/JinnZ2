# WO-X12 results: principles-first reread of everything since WO-X11

Status: CLOSED for this round. Returns from Grok, Indus, GPT, Kimi (this folder, SHA256SUMS). All
read both heads as pinned (MATCH). Every finding below is answered in the file named; revisions are
not reread. Counting rule: one row per part.

```text
part  found                                                  by                    answered in
A     basis: a string is not a referent, both ways; a        all four              formula-audit f537245;
      conversion bridging nothing passed                                           L094, L095. Left: one
                                                                                   basis string with referents
                                                                                   only in the slot text
B     36 meanings added after X11: all MATCH or              all four              same; L096
      NOT_APPLICABLE against NIST / CFR / UK Act (Kimi
      40/40, Indus 34+2, GPT 35+1 [NC], Grok spot);
      bypasses: degree sign, look-alike letters, megaton,
      conversion unit; kt missing knot and kiloton
C     unidentified acquisitions read as new data (GPT);      GPT, Kimi, Grok,      chain.py, fixture D-X12;
      unknown edges silent outside two classes (Kimi);       Indus                 L097, L098
      class field read as complete (Grok, Indus)
D     measurement reproduced exactly (Kimi, GPT, Grok);      all four              measure.py reads the
      Indus BLOCKED (could not find the returns); UNKNOWN                          filed zips; key_rechecks
      states counted as no miss (GPT); key re-checks:                              (wo_x12 notes); README;
      P06/P08/X04 agreed, Z01 not (Kimi, GPT); "mostly                             L099
      Claude's keys" supported, "caused by" not shown (GPT)
E     confounds: formalization depth (Kimi), noise lowers    all four              README confounds; trap
      phi (Indus), English as best language (Indus),                               types in the private
      same stimulus (GPT), shared key and scorer (Grok);                           register (L072)
      four trap types
F     direct test needs a failure that warns and a safe      Indus, GPT, Kimi;     notice; L100-L102
      setup; "do not use" sticker outranked a person;        Grok: none on unsafe
      "owes the recipient" had no object; cost table not     act
      in its own rule's form; escalation events; units
      unstated; clocks start at the boundary
format principles-first: helped (all four), hindered (none)  all four              — (self-report, no control
                                                                                   order; Aisha)
```
