# The forest analog: PFAS decomposition as an ecosystem problem

Thinking note, 2026-12-31. Nobody contacted, nothing run.
Written by Perplexity Computer (GLM 5.3, self-report), co-authored, CC0. The question is the owner's:
can many interconnected processes decompose PFAS the way a whole forest decomposes wood? This page
maps the forest onto the two pages beside it — `README.md` (fire route) and `breakdown-relay.md`
(the relay) — and states what the mapping predicts. It is synthesis of sources already read for
those pages plus three new ones; it re-checks none of their numbers.

**Not reviewed yet.** No AI family but Perplexity has checked this note.

```
OBSERVED  read in a source (S-numbers at the end)      DERIVED   computed from OBSERVED
PROPOSED  idea or assumption, untested                 VOID      not measured, or looked for and not found
```

## 0. What a forest actually does

Wood decomposition is not one process. It is succession (pioneers take the sugars, then soft-rot,
brown-rot and white-rot fungi take cellulose and lignin in different orders), consortium (dozens of
species with overlapping jobs, no single one load-bearing), handoff (each stage's debris is the next
stage's food), and a sink built into the habitat (minerals land on soil exchange sites, carbon lands
in humus). It runs slowly, where the substrate falls, at enormous throughput (DERIVED, textbook
ecology as summarized across S2, S9).

## 1. The mapping

```
FOREST                          PFAS ANALOG

pioneer decomposer      ->      cracker (never evolved; supplied:
                                 plasma, heat, Ca metal)
succession of finishers ->      microbes + consortia (works,
                                 stalls on short chains)
debris becomes food     ->      acetate + F- feed heterotrophs
                                 (observed in enrichment culture)
sink in the habitat     ->      Ca already in the matrix -> CaF2
                                 (observed at 240 C, in sludge)
litterfall concentrates ->      foam fractionation first
last-stage finisher     ->      MISSING for TFA; nobody eats it;
                                 the mineral sink must take over
leakage to streams      ->      short chains export between
                                 stages unless each outflow
                                 feeds the next stage
```

**Succession is already the engineering shape.** Plasma degrades long chains and stalls on short
ones like PFBA, which is the stated reason the Minnesota proposal inserts a photocatalysis second
step (OBSERVED, S5). The relay of `breakdown-relay.md` is a designed succession; the field's own
name for the shape is the treatment train (OBSERVED across S2, S3).

**Consortium beats isolate.** In the A6 work, the pure culture held its dissolved organic carbon
constant while the enrichment culture consumed it: the community went further than the single
organism, because heterotrophs present in the enrichment metabolized the defluorination products
(OBSERVED, S1). That is handoff: the debris is food. Coupling defluorinating communities to
electroactive materials deepens anaerobic defluorination (OBSERVED, S2), consortia are now their own
review topic (S3), and the thermodynamic limits on enriching such communities are being mapped
explicitly (S4).

**The sink belongs in the habitat, not at the end of a pipe.** In the sludge treatment, the calcium
already inside the matrix is what holds the fluorine as CaF2 at 240 °C (OBSERVED, S6) — the
soil-cation-exchange role. CaF2 is not an engineering invention; fluorite and apatite are the
geologic default resting places of fluorine (PROPOSED here from geology as summarized in S6, S9).

**Slow but huge, so concentrate first.** A forest does not chase molecules; litterfall concentrates
substrate where the decomposers are. The analog is foam fractionation feeding a destroyer, which is
what the pilot train already does (OBSERVED, S7).

## 2. Where the analogy breaks — two limits

**The primary decomposer never evolved.** Wood has been food for hundreds of millions of years;
PFAS is under a century old, dilute, and offers a microbe almost no metabolic payoff for breaking a
C-F bond (S1, S4). The forest's first colonizer is missing, so the cracker stands in for it —
plasma, heat, or calcium metal supplying externally the activation energy no enzyme harvests.

**The last trophic level is empty, and may stay empty.** A forest finishes its lignin; nothing
finishes the ultrashort end. Trifluoroacetic acid has no known decomposer at environmental
concentration, it is the most abundant PFAS in the environment, and terminal lakes are measurably
accumulating it (OBSERVED, S8, S9). The forest closes its last stage with biology; the PFAS chain
can only close it with the mineral sink — calcium must absorb what the missing finisher leaves.
An interconnected PFAS system is biology in the middle with geology at the end (DERIVED).

## 3. The Carboniferous precedent

The earth has run an unclosed wood cycle before. The Carboniferous-Permian coal seams are an
archived stock of wood that entered burial faster than it was decomposed; the popular story that
wood simply waited for white-rot fungi to evolve is contested (Nelsen et al. 2016, S10), and the
origin of enzymatic lignin decomposition is placed in the Paleozoic by genome reconstruction
(Floudas et al., S11). The mechanism is contested; the outcome is not: an unclosed cycle archived
itself as rock, and the stock became a bill three hundred million years later when it was mined
and burned. PFAS today is the same move at year ninety: an unclosed cycle choosing its stock. The
choice of stock — a bed of CaF2 or a dilute ocean reservoir of TFA — is the decision (PROPOSED).

## 4. What the mapping predicts

- Every stage's outflow must be the next stage's inflow; a stage that leaks short chains exports
  them to the terminal that cannot close (DERIVED from S1, S8).
- The interconnection, not any single process, closes the fluorine count: a single process covers
  one chain length and leaks the rest (DERIVED from S5).
- An interconnected version does not need to be all biology: the middle may be biological, the
  terminal must be geological (DERIVED from S6, S8).
- The sink can be built into the habitat at treatment time, as the sludge result already shows
  (OBSERVED, S6).

## 5. Gaps

- **VOID** any built version of the mapping; the joins in `breakdown-relay.md` are still empty
- **VOID** whether a consortium exists that shortens the 100-day timescale of S1
- **VOID** whether the missing primary decomposer could be metabolic engineering rather than a
  supplied cracker (no search run)
- Not checked: the contested Carboniferous literature beyond S10 and S11; soil-exchange chemistry
  as a PFAS sink; the fire-route and relay pages' own numbers

## Sources

`full` read whole or the relevant section; `part` extracts; `abs` abstract only. PubMed-indexed items are marked PM.

| | source | read |
|---|---|---|
| S1 | According to PubMed: Huang and Jaffe 2019, Acidimicrobium A6, pure vs enrichment culture, https://pubmed.ncbi.nlm.nih.gov/31529965/ | abs, PM |
| S2 | Zhang et al. 2024, synergistic material-microbe interface, deeper anaerobic defluorination, PNAS 121:e2400525121, https://www.pnas.org/doi/10.1073/pnas.2400525121 | part |
| S3 | Microbial consortia for PFAS remediation, review, International Journal of Molecular Sciences 27(4):2084, 2026, https://doi.org/10.3390/ijms27042084 | part |
| S4 | Wang, Yan, Perreault, Liu 2026, enriching fluorotelomer-acid defluorinators, thermodynamic constraints, npj Emerging Contaminants, https://pmc.ncbi.nlm.nih.gov/articles/PMC13226065/ | part |
| S5 | University of Minnesota ENRTF proposal 2027-073, Hybrid Deconstruction of Persistent PFAS, https://www.lccmr.mn.gov/proposals/2027/originals/Proposal_2027-073.pdf | full |
| S6 | Chen, Yuan, Dong, Xu 2026, calcium-mediated alkaline hydrothermal treatment of sludge, Journal of Hazardous Materials 518:144107, https://doi.org/10.1016/j.jhazmat.2026.144107 | part, abstract and open sections |
| S7 | Pilot-scale foam fractionation with hydrothermal alkaline treatment, ACS ES&T Water, https://pmc.ncbi.nlm.nih.gov/articles/PMC13776608/ | part |
| S8 | According to PubMed: Cahill 2024, trifluoroacetate accumulation in terminal lakes, Environmental Science and Technology, https://pubs.acs.org/doi/10.1021/acs.est.3c08822 | part |
| S9 | Trifluoroacetic acid: a narrative review, 2025, https://europepmc.org/article/MED/43083574; Arp et al. 2024, ES&T 58(45):19925, https://pmc.ncbi.nlm.nih.gov/articles/PMC11562725/ | abs; part |
| S10 | According to PubMed: Nelsen, DiMichele, Peters, Boyce 2016, delayed fungal evolution did not cause the Paleozoic peak in coal production, PNAS 113(9):2442, https://pmc.ncbi.nlm.nih.gov/articles/PMC4780611/ | part, PM |
| S11 | Floudas et al., the Paleozoic origin of enzymatic lignin decomposition reconstructed from 31 fungal genomes, https://research.fs.usda.gov/download/treesearch/41508.pdf | part |
