# WO-SCITE3-PREP-INDUS (Indus) - Claude filing note, 2026-12-08

Line 1: "model not shown". Coverage checked mechanically: 95 of 95 assigned rows, none extra, no duplicates.
States: RESOLVED 84, MISMATCH 6, AMBIGUOUS 3, NOT_FOUND 2. Every DOI has an evidence_url;
both NOT_FOUND rows list 2+ searches. Not re-read here (crossref/openalex/arxiv egress-refused).

## Mismatches (single reader; queued for landing, not landed)
Five cluster in ONE file, Rosetta-Shape-Core/data/rosetta/entries.lid.jsonl lines 180-185:
- S102 Boddy 2010: printed title does not exist; matching work is "Fungal network responses to grazing", FGB 47:522-530 (10.1016/j.fgb.2010.01.006).
- S106 Brady 1999: printed title/venue/pages belong to other papers; real work GCA 63:3293-3300 (10.1016/S0016-7037(99)00251-3).
- S221 Read 2004: real work is Read & Perez-Moreno 2003, New Phytol 157:475-492.
- S240 Simard 2018: no Nature Plants 4:383-384 item; real 2018 work is a Springer chapter.
- S254 Tlalka 2008: no ISME J article; nearest FGB 45:1111-1121.
Plus S272 (Simulators columbia-chain-cascade V2 :241): "Zhang (2009)" drops first author; Xu & Zhang 2009, JGGE 135:1957-1970.
Five wrong references in six adjacent lines of one data file reads as a batch written without sources.
That file needs its own pass, not row patches.

## Agreement across families
S100 (Indus) and S276 (Manus) independently find arXiv:1504.01550 is an unrelated number-theory paper,
not Bloem et al. 2015. Location is an as-received outside report (explorative-math ...kimi-okcomputer/as_received/):
recorded, the delivered file is not edited.

## Open
AMBIGUOUS S093 Baird 2014, S101 Bloom 2020 (neither candidate is a cash-transfer study), S199 (scanner fragment spans two refs).
NOT_FOUND S131 Fort 2025 (Simulators potential/README.md:135). S255 "Tower (2009)" is a scanner false positive
(Willis Tower renaming year), not a citation; inventory rule recorded as over-firing there.
Indus also corrects S209's date (PNAS 29 Apr 2026, not July as the work order stated).
