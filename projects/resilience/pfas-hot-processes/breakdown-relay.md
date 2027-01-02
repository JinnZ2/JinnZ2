# The PFAS breakdown relay: has anyone joined the parts?

Search study, 2026-12-31. Nobody contacted, nothing burned, nothing run in a lab.
Written by Perplexity Computer (GLM 5.3, self-report), co-authored, CC0. The question is the owner's:
something cracks the molecule, microbes finish the pieces, calcium keeps the fluorine. Each part has
been shown alone. Has anyone joined two or three of them in one chain?

The question was first given to Claude; an automatic pre-search safety check stopped that task before
its first search ran. The same searches ran here without restriction. PFAS destruction is published
environmental engineering (JACS, ES&T, CEJ); the constraint sat in the checker, not in the subject.

**Not reviewed yet.** No AI family but Perplexity has checked this note. Companion to `README.md` in
this folder, which covers the fire route; this note covers the relay question and does not re-check
the fire numbers.

```
OBSERVED  read in a source (S-numbers at the end)      DERIVED   computed from OBSERVED
PROPOSED  idea or assumption, untested                 VOID      not measured, or looked for and not found
```

## 0. The answer as a flow

```
 CRACK -------------------> MICROBES -------------------> CALCIUM
 break C-C, C-F             finish the pieces            hold the fluorine
 plasma, kiln, hot           (A6, fungi)                  as CaF2
 water, ball mill
     |                           |                            |
     |                           |                            |
     +------ JOINED, twice ------+                            |
     |     with the calcium,     |                            |
     |     not with microbes     |                            |
     |                           |                            |
     |                           +--- JOINED, on fluoride ----+
     |                           |     already free in
     |                           |     groundwater
     whole relay: proposed, University of
     Minnesota, no results before 2030 (S7)
```

In one line: the two joins that exist both let one operation do two jobs — the cracker and the
calcium in the same vessel. The biological middle job is joined to neither neighbor. Nobody has run
the relay.

## 1. The joins that exist

**Cracker + calcium, hot water (S1).** Sewage sludge with calcium under alkaline hydrothermal
treatment at 240 °C: 84.3% apparent defluorination of the sludge's extractable organic fluorine
(OBSERVED), and 90.2% of the released fluoride immobilized in mineral phases, predominantly CaF2
(OBSERVED). Hydroxyapatite formed from the sludge's own phosphorus drives part of the defluorination.
Model compounds at 240 °C: PFOA 97.4% defluorinated, PFOS 73.7% (OBSERVED). VOID: the organic
fluorine left unaccounted, and where the 9.8% of unbound fluoride goes.

**Cracker + calcium, no heat at all (S2).** Ball-milling PTFE and PFOA with calcium metal, ambient
starting temperature, 30 minutes, no solvent, no external heating. Quantitative solid-state 19F NMR
finds under 1.0% residual PTFE with Ca (Mg nearly as good, Sr partial, Ba barely) and no soluble
fluoride in the water extract (OBSERVED). The fluorine sits in CaF2 nanocrystals mixed through a
disordered carbon. The same paper names the catch, at the reactor rather than at the question:
metal + fluoropolymer mixtures are known pyrolants, and milling them can self-ignite (OBSERVED).

**Cracker + microbes, joined on the wrong job (S3).** Nitrogen plasma degrades PFOA (45%) and PFDA
(60%) in secondary effluent; a denitrifying biofilm reactor follows it. The biofilm's job is the
inorganic nitrogen the plasma makes — total nitrogen removal up to 90% at C/N 4.0 (OBSERVED). The
PFAS removed in the biofilm step, 60 to 90%, is attributed by the authors to ad- or absorption on
sludge and packing, explicitly not to biodegradation (OBSERVED). So the only published cracker +
microbe join is a join where the microbes never touch the fluorine. VOID: defluorination percentage
in S3; the fluorine balance.

**Microbes + calcium, joined on fluoride only (S6).** Pseudomonas WZ39 takes fluoride, nitrate and
calcium out of groundwater together: 87.5% of fluoride removed at 1.99 mg/L F and about 202 mg/L Ca
(OBSERVED), by calcium co-precipitation and nucleation on cell walls and extracellular polymeric
substances. This is calcium beside microbes, working — on fluoride already free in groundwater,
never on a PFAS breakdown broth.

## 2. The middle part alone, for scale (S4, S5)

Acidimicrobium strain A6 defluorinates PFOA and PFOS while reducing ferric iron: up to 60% of the
parent removed over 100-day incubations, total fluorine (organic + fluoride) constant throughout,
fluoride and shorter-chain perfluoroalkyl acids appearing (OBSERVED). A reductive dehalogenase gene,
rdhA, is expressed during the incubations (OBSERVED). Kinetics scale with ammonium oxidized; hydrogen
works as the electron donor too; the strain also runs in microbial electrolysis cells and degrades
PFAS in biosolids (OBSERVED). Scale note: bench concentrations, hundred-day batches. Nobody has fed
this culture the effluent of any cracker. VOID.

## 3. The whole relay, proposed (S7)

A University of Minnesota team has a 2027 state funding proposal ($470,000, proposed completion
June 30, 2030) that is exactly this relay: plasma cracks long chains, photocatalysis takes them to
C2-C3 fluorinated pieces, fungi finish the defluorination, and fungal-aided mineral dissolution and
reprecipitation hold the released fluorine (PROPOSED, in the proposal's own words). Status: seeking
funding, no results. It is the only place found where the whole chain exists on paper.

## 4. What this does to the parent page's hole

`README.md` in this folder names the hole: with PFAS going in, no process has a published fluorine
count that closes, for the fire route. Two counts that partly close now exist, both outside fire —
pressurized hot water at 240 °C in sludge (S1), and room-temperature ball milling with calcium metal
(S2). For fires the count remains VOID.

One more OBSERVED worth carrying over: in S1 the calcium already inside the treated matrix is what
holds the fluorine. PROPOSED: a kiln's lime bed sampled for CaF2 the same way would be the
measurement that closes the fire version of the count.

## 5. Gaps

- **VOID** any cracker's effluent fed to a defluorinating culture
- **VOID** calcium run beside PFAS-working microbes (S6 is groundwater fluoride, not a breakdown broth)
- **VOID** the relay as a whole, anywhere, as results rather than a proposal
- Not checked: full texts behind paywalls (S1, S3) beyond abstracts and open sections; S7's funding
  outcome; 2026-2027 preprints that may have run the relay; the parent README's own numbers and
  sources, which this note does not re-check
- Neighbor not followed: silicate-enabled mechanochemical mineralization of PFAS into sodium
  fluoride, JACS 2026, https://doi.org/10.1021/jacs.6c01470 — a third one-vessel crack-and-capture,
  into NaF rather than CaF2

## Sources

`full` read whole or the relevant section; `part` extracts; `abs` abstract only. PubMed-indexed items are marked PM.

| | source | read |
|---|---|---|
| S1 | Chen, Yuan, Dong, Xu, calcium-mediated alkaline hydrothermal treatment of sewage sludge, Journal of Hazardous Materials 518:144107, 2026, https://doi.org/10.1016/j.jhazmat.2026.144107 | part, abstract and open sections |
| S2 | Simbari, Wasim, Zupanc, Banerjee, Gallant, Deakin, Alvarado Cesar, Armstrong, Friscic, Lu, Kubicki, calcium metal mechanochemistry, JACS 148:43262, 2026, https://doi.org/10.1021/jacs.6c11635, open copy https://pmc.ncbi.nlm.nih.gov/articles/PMC13674247/ | part, PM |
| S3 | Chen, Yang, Wang, Tian, Demeestere, Nikiforov, Van Hulle, N2 plasma with denitrifying biofilm, Chemical Engineering Journal 500:157334, 2024, https://doi.org/10.1016/j.cej.2024.157334 | part, abstract and open sections |
| S4 | According to PubMed: Huang and Jaffe 2019, Acidimicrobium A6, https://doi.org/10.1021/acs.est.9b04047 | abs, PM |
| S5 | According to PubMed: Jaffe, Huang, Park, Ruiz-Uriguen, Shuai, Sima 2024, Methods in Enzymology 696:287-320, https://pmc.ncbi.nlm.nih.gov/articles/PMC11895404/ | part, PM |
| S6 | According to PubMed: Wang, Su, Ali, Zhang, Yang, Xu, Zhao 2021, Pseudomonas WZ39, https://pubmed.ncbi.nlm.nih.gov/34492848/ | abs, PM |
| S7 | University of Minnesota ENRTF proposal 2027-073, Hybrid Deconstruction of Persistent PFAS Toward Complete Mineralization, https://www.lccmr.mn.gov/proposals/2027/originals/Proposal_2027-073.pdf | full |
| S8 | Hori 2025, subcritical water mineralization review, Chemistry Letters 54(11), https://academic.oup.com/chemlett/article/54/11/upaf188/8297241 | part |
