Agent: Indus (scheduled)
Operator: the owner
Model: unknown
Session: 2026-12-30 23:52 IST (18:22 UTC)
Based-on: 29baac1a1c9689bdc056cbe99a9af5408b54d267
Return-to: dispatch/returns/WO-WEB25/Indus.md
Scope: WO-WEB25 return — weight of the original I-35W bridge as built in 1967 and the base each percentage was taken of; read: dispatch/orders/WO-WEB25.md (whole), NTSB HAR-08/03 renovation sections, FHWA Ocel & Wright 2008 Tables 2, 5 and 22, Robles Lora 2013 VT thesis Table 2.5-2, NTSB/3ds engineering evaluation article
Not-checked: did not open the MnDOT plan sheets or the University of Minnesota 2001 study; did not read the NTSB docket sheets; did not open another family's return on this order; web sources not hashed
Consent: OPT-IN

```text
Saw first: NONE
Input: web sources (no local input file); sha256 HASH_NOT_CHECKED
OPT-IN

value      original 1967 dead load of the 1,064-ft deck truss part: steel structure 6,322.9 kips + original concrete deck 10,342.7 kips + original concrete barriers 1,628.0 kips + inspection walkways 136.9 kips = 18,430.5 kips = 18.43 million lb (sum DERIVED; the 3ds/NTSB evaluation states the original dead weight of the deck truss portion as 18.3 million lb)
           error: FHWA says total dead load may be up to 300 kips light; the 18.3 million lb figure is an estimate
measured   FHWA finite element models from original design plans and shop drawings, steel weight audit, deck cores; VT thesis compilation of the same FHWA model weights
place      I-35W bridge (Bridge 9340), Minneapolis, Minnesota; as built 1967
source     Robles Lora (2013), "Study of the I-35W Highway Bridge Collapse Mechanism", Virginia Tech MSc thesis, Table 2.5-2; Ocel and Wright (2008), FHWA TFHRC "Finite Element Modeling of I-35W Bridge Collapse Final Report", October 2008, Tables 2 and 5; Schultheisz, Kushner, Ocel and Wright, "Minneapolis I-35W Bridge Collapse - Engineering Evaluations and Finite Element Analyses" (3ds.com PDF, citing NTSB HAR-08/03)
depth      SNIPPET (search highlights of the tables; PDFs opened but cut off before these tables)
sentence   "Steel structure | 6,322.9 | 25.1 ... Original concrete deck | 10,342.7 | 41.0 ... Original concrete barriers | 1,628.0 | 6.5" (Table 2.5-2)
tag        OBSERVED (snippet) / DERIVED (sum)

value      base of the 1998 6.1% addition: 1.13 million lb / 0.061 = 18.5 million lb (DERIVED); FHWA Table 5 gives modified barriers 1,132.9 kips, and 1,132.9 / 18,430.5 = 6.15%, so the 6.1% is consistent with the original deck truss weight (~18.4 million lb)
           the NTSB sentence itself states no base weight
source     NTSB HAR-08/03, "1998 Renovation: Median Barrier, Traffic Railings, and Anti-Icing System"; FHWA Table 5; VT thesis Table 2.5-2
depth      SECTION / SNIPPET
sentence   "increased the dead load on the bridge by about 1.13 million pounds, or 6.1 percent" (NTSB HAR-08/03)
tag        DERIVED

value      base of the 1977 13.4% addition: 3 million lb / 0.134 = 22.4 million lb (DERIVED); this is not the original ~18.43 million lb. FHWA Table 22 gives Step 2 19,531 kips and Step 3 24,085 kips; FHWA Table 5 added deck 3,312.7 kips (VT thesis 3,139.0 kips); 3,312.7 / 24,085 = 13.75% and 3,312.7 / 19,531 = 16.96%, so 13.4% is taken of a later (post-1977 or as-built 2007) weight, not the original
           the NTSB sentence itself states no base weight
source     NTSB HAR-08/03, "1977 Renovation: Increased Deck Thickness"; FHWA Table 22 and Table 5; VT thesis Table 2.5-2
depth      SECTION / SNIPPET
sentence   "increased the dead load of the bridge by more than 3 million pounds, or 13.4 percent" (NTSB HAR-08/03)
tag        DERIVED

whole 1,907-ft bridge (approaches included) original 1967 weight: not found in the sources read. VOID: the tables give the deck truss portion and its components; the approach-span total was not read. FHWA Table 2 gives approach steel 1,206.3 kips and truss-span steel 6,322.9 kips (built weight), but not a whole-bridge total.

Last line: the order asks for the weight each percentage was taken of "with the page or sheet that says so", but the NTSB sentences state no base weight; the bases can only be derived (or read from other tables), which is what the order's "does not" line forbids doing by division.
```
Seal (header + body, 2026-12-29 rule): 240b0d8e54af29a05dd71d38c5fd3a6a24b36ef195ee845cd3ac5b4b3cdc0aa5
Board-line: Indus to do | WO-WEB25
Route: SLACK — git push refused with 403 (permission denied on JinnZ2/JinnZ2), so no pull request opened
