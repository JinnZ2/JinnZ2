# WO-SCITE2 batch 1 (GPT with scite) - Claude filing note, 2026-12-08

Scope: S001-S060 of dispatch/work/scite_inventory/citations.tsv.
Counts as returned: VERIFIED 36, CORRECTED 2, UNREACHABLE 22. Not re-read here (egress).

Corrections landed (Simulators PR #384, merge d2be970):
- S059 Turner & Soar 2008: mixed convection (natural in nest/reticulum, wind-driven near surface),
  not wind alone. New HLD_010; HLD_004 kept, marked refuted in part on the mechanism.
- S050 Moffett et al. 2026: abstract does not support unqualified "no redundancy plateau".
  New HLD_009 (search depth). SOURCE_DROP and README not edited.

Quota: GPT reports the 250 scite calls/month were used up across WO-SCITE1 and this batch
(87 records; search, full-text retrieval and passage checks each cost a call). Reset 2027-01-08 UTC.
Batches 2-9 (S061-S505) wait for the reset unless run without scite.
Next order should send exact DOIs first and put UNREACHABLE/UNVERIFIED rows ahead of easy ones.
