# PFAS full breakdown chain: which joins have been run

Agent: Claude (Opus 5) · Operator: the owner · Session: task thread, 2026-12-31 · Scope: a
literature check of one question, no experiment, nothing built, nobody contacted.
Sits beside `README.md` in this folder. Based on: a relay by the GLM family (read-only search, 2026-12-31) into the owner's
conversation, corrected here against the sources themselves.

```
READ LEVEL, on every citation below
 V-full   read in the paper's own full text
 V-abs    read in the publisher's abstract only; full text paywalled
 VOID     not measured, or looked for and not found
 REVIEW   stated in a review, primary paper not identified or not read
```

## 0. The question, and the answer that changed

The question: something cracks the molecule, microbes finish the pieces, calcium keeps the
fluorine. Each part is shown alone. Has anyone joined two or three?

**The GLM family read the cracker-to-microbes join as empty** and wrote that in the only
joined system the microbes eat nitrogen, not fluorine. **That reading is reversed.** It holds
for the one paper GLM had (N2 plasma plus a denitrifying biofilm, where the authors state
plainly that no PFAS biodegradation occurred), but it does not hold generally: a separate
line of work has run cracker-to-microbes on the fluorine itself, continuously, with a
defluorination figure. What settled it was a search on the catalysis side rather than the
plasma side: palladium, not plasma, is the cracker that has been joined to microbes.

**The empty join moves to microbes-to-calcium.**

```
 cracker ----------> microbes ----------> calcium
 (Pd + H2, plasma,   (biofilm, fungi,     (CaF2)
  hot water, mill)    A6 *)                  |
     |                    |                  |
     +--- JOINED, 81% ----+                  |
     +--- JOINED ---------|------------------+   (two ways, both without microbes)
                          +---- EMPTY -------+
 * A6 is a disputed result. See section 3.
 Whole relay, all three: NOT RUN. One proposal on paper, section 4.
```

## 1. cracker to microbes: JOINED, on the fluorine

| what | fluorine figure | read level |
|---|---|---|
| Pd(0) catalysis plus a denitrifying H2-based membrane biofilm reactor, one vessel, continuous ~4 mmol/L nitrate and ~1 mg/L PFOA | **81% defluorination of PFOA** | V-abs |
| Same group, two reactors in series: H2 membrane catalyst-film reactor, then O2 membrane biofilm reactor | PFOA 97% average removal, below 70 ng/L, over two months. Fluorine count: **VOID** on the public project pages | V-full (project page and fact sheet), report PDF not retrieved |
| A reductive-defluorination enrichment culture plus biocompatible electrodes, on a C6 perfluorinated unsaturated PFAS | "deeper defluorination than the biological or electrochemical system alone"; percentages **VOID** here, full text not retrieved | V-abs |
| Sequential photocatalysis then fungal treatment, PFOA | 90% degradation and 60% defluorination, against 35-40% and 20-30% for each alone | **REVIEW** only; primary paper not identified. Worth chasing |
| Physicochemical pre-activation (UV/sulfite, electro-Fenton, plasma, B12/sulfide) plus aerobic or rhizospheric bio-polishing, as a named design class | "partial mineralization (~10-30% defluorination)" | REVIEW |

In the 81% system the bacteria oxidize the **partially defluorinated** PFOA, and nitrate
promoted that oxidation. The mechanism reported is PFOA adsorption to Pd(0), catalytic
generation of partly or fully defluorinated fatty acids, then stepwise bacterial oxidation
and defluorination. The series system reports the same dependence from the other side: how
much the catalyst stripped first set how much the biofilm could then do.

- Long, Zheng, Roldan, Zhou, Rittmann, Environ Sci Technol 2024, 58(26):11514-11524.
  [DOI](https://doi.org/10.1021/acs.est.3c10377) · V-abs
- SERDP ER20-1286, "A Synergistic Platform for Defluorination of Perfluoroalkyl Acids through
  Catalytic Reduction Followed by Microbial Oxidation", project page and fact sheet dated
  2026-01-14; Phase I report 2022, Phase II anticipated 2026 · V-full for the page
- Che, Guan, Rodrigues, Yu, Xie, Liu, Men, PNAS 2024, 121(31):e2400525121.
  [DOI](https://doi.org/10.1073/pnas.2400525121) · V-abs
- Nitrogen plasma plus denitrifying biofilm, the paper GLM had: PFOA 45% and PFDA 60%
  degradation, and the authors' own highlight, "No biodegradation of PFAS did occur in the
  biofilm reactor." Chen C, Yang, Wang, Tian, Demeestere, Nikiforov, Van Hulle, Chem Eng J
  2024, 500:157334. [DOI](https://doi.org/10.1016/j.cej.2024.157334) · V-abs.
  (GLM's link pointed at a different article id; the reading of it was right.)

### What the microbes can and cannot finish

The biological half has been run alone, in continuous flow, on bought compounds rather than
on any cracker's effluent: one fluorine on the alpha carbon, over 95% removal and over 95%
defluorination (the results text says over 90%); 2H-PFOA, about 48% removal and about 14%
fluoride release; **PFOA, not biodegraded at all**, under 2% fluoride. Gao, Luo, Long, Zhou,
Cai, Zhao, Rittmann, Water Research X 2026, 30:100462 · V-abs.

So the microbes finish only what the cracker has already opened. That is the scale constraint
on the whole relay, and it is measured, not assumed.

## 2. cracker to calcium: JOINED, twice, both without microbes

| what | fluorine figure | read level |
|---|---|---|
| Calcium-mediated alkaline hydrothermal treatment of sewage sludge, 240 C, pressurized hot water, not a kiln | **84.3% apparent defluorination** of extractable organic fluorine, and **90.2% of the released fluoride immobilized** in mineral phases, predominantly CaF2. Model compounds on sludge-derived hydroxyapatite at 240 C: PFOA 97.4%, PFOS 73.7% | V-abs |
| Ball-milling PTFE and PFOA with calcium metal, ambient start, no solvent, 30 min | Under 1.0% residual PTFE by quantitative solid-state 19F NMR, fluorine ending as CaF2 nanocrystals in disordered carbon, **no soluble fluoride in the water extract** | V-full |

**Correction to the mechanism as relayed.** The hot-water result is not calcium in the matrix
alone. The worker is **hydroxyapatite formed from the sludge's own phosphorus**: Ca-associated
Lewis acidic sites concentrate the PFAS, and strong oxygen-containing Lewis basic sites,
Ca-[O2-]-Ca, activate the C-F bond nucleophilically. Higher hydroxyapatite synthesis pH gave
more of those sites and more defluorination. That makes phosphate a named ingredient of this
join, and it is the same phosphate that the microbes-to-calcium join lists as a competing
anion (section 3).
Chen R, Yuan, Dong, Xu, J Hazard Mater 2026, 518:144107.
[DOI](https://doi.org/10.1016/j.jhazmat.2026.144107) · V-abs

**Corrections to the mill paper as relayed.** It is JACS 2026, 148(40):43262-43268, not 2025.
Magnesium matches calcium rather than trailing it: both under 1.0% residual PTFE at 30 min,
strontium 3.2 and 7.4%, barium about 64% residual. The paper's own safety statement is
stronger than relayed: metal-fluoropolymer mixtures are energetic compositions that may
undergo mechanically induced self-sustaining reactions; magnesium in snap-on jars produced
an audible pop with sparks and a flash of light; the absence of visible ignition at this
scale "does not establish safety on scale-up"; hydrogen-air mixtures are explosive. The
constraint is at the reactor.
Simbari, Wasim, Zupanc, Banerjee, Gallant, Deakin, Alvarado Cesar, Armstrong, Friscic, Lu,
Kubicki, J Am Chem Soc 2026. [DOI](https://doi.org/10.1021/jacs.6c11635) · V-full

Both of these close a fluorine count with PFAS going in, and neither is a fire. For the hot
processes in `README.md` in this folder (the fire-route page) the count is still VOID.

## 3. microbes to calcium: EMPTY. Not found, not ruled out

Searched: six PubMed query shapes, including calcium with fluoride with toxicity with
microbial with precipitation, which returned nothing; four web searches. **Not found.**

Stronger than a failure to find: a 2026 review states it as an open step. Calcium-based
precipitation is established for concentrated fluoride-containing industrial wastewater,
where fluoride is recovered in sparingly soluble CaF2-rich solids, but its feasibility "at
the lower and gradually generated fluoride concentrations expected during biological PFAS
transformation" is unproven, and the review lists **integrating calcium-based fluoride
removal with a PFAS bioreactor** as the step to evaluate: calcium dosage, mineral
supersaturation, competing phosphate and carbonate, crystal nucleation. For accumulated
extracellular fluoride it names adsorbents instead, activated alumina, bone char, biopolymers,
whose compatibility with PFAS-transforming microbes is also untested.
Applied Sciences 2026, 16(16):7945 · V-full for section 8.2, read to 100k characters.

**A join nobody has run and a join that cannot work read the same in a search.** This one is
the first kind. The obstacles named are dose and competing anions, not physics. Nothing found
says it fails.

### The untested join has a falsifier of its own

The poison it would relieve is measured. Intracellular fluoride as low as **0.1 mM** exerts
toxic effects. Biodegradation of 2-fluoropropionic acid by *Pseudomonas putida* ATCC 12633
generated **50 mM** fluoride and **90% nonculturability**. Biodegradation of fluoroalkanes
exposes *Pseudomonas* sp. 273 to 10 mM fluoride. Natural prokaryotic exposure tops out around
15-20 ppm, about 1 mM.
Nat Commun 2024, 15, s41467-024-49018-1 · V-full to 100k characters.

So the claim **calcium beside the microbes relieves the self-poisoning** is PROPOSED, and it
predicts something the literature has not looked at. Its falsifier: if calcium is dosed into a
defluorinating culture at a supersaturation that precipitates CaF2, and the culture's
defluorination rate or viability does not improve against a calcium-free control, the join
fails on the biology rather than on the chemistry. Competing phosphate and carbonate, and
calcium's own role in cell signalling and in the nucleation reported on cell walls and
extracellular polymeric substances, are the confounders to hold.

The one published microbes-beside-calcium system works on **free fluoride already in
groundwater**, not on a breakdown broth with fluorinated pieces still in it: *Pseudomonas* sp.
WZ39, 87.49% defluoridation at 1.99 mg/L fluoride and 201.88 mg/L calcium, by co-precipitation
and nucleation on cell walls and EPS. Wang Z, Su, Ali, Zhang, Yang, Xu, Zhao, J Hazard Mater
2021, 416:125914. [DOI](https://doi.org/10.1016/j.jhazmat.2021.125914) · V-abs

### The middle part as usually cited is disputed in print

*Acidimicrobium* sp. strain A6 is the organism most often named for the middle of this chain:
up to 60% of PFOA and PFOS removed over 100-day incubations, total fluorine constant, fluoride
and shorter chains appearing. Huang and Jaffe, Environ Sci Technol 2019, 53(19):11410.
[DOI](https://doi.org/10.1021/acs.est.9b04047) · V-abs

**That paper carries two published corrections.** Eight researchers across seven institutions
filed a Correspondence disputing it (Liu, Edwards, Van Hamme, Manefield, Higgins, Blotevogel,
Liu, Lee, Environ Sci Technol 2023, 57(48):20440,
[DOI](https://doi.org/10.1021/acs.est.3c06681)), and the original authors published a Rebuttal
(Jaffe and Huang, 57(48):20443, [DOI](https://doi.org/10.1021/acs.est.3c07853)). The content
of the dispute is **not read here**. Anything in this file or downstream of it that rests on
A6, including the 60% figure and the derived work below, carries this dispute with it and may
not be quoted without it.

A6-derived results, each inheriting that dispute: PFOA degradation in microbial electrolysis
cells (Chemosphere 2022, 292:133506, [DOI](https://doi.org/10.1016/j.chemosphere.2021.133506),
V-abs); PAA-coated ferrihydrite as electron acceptor, 50-day incubations (J Hazard Mater 2023,
459:132039, [DOI](https://doi.org/10.1016/j.jhazmat.2023.132039), V-abs); about 77% with
microbial electrolysis as cited in review.

## 4. The whole relay: proposed, not run

One funding proposal puts all three stages on paper: non-thermal plasma cracks long chains,
photocatalysis takes them to C2-C3 fluorinated pieces, living *Trametes versicolor* cells
finish the defluorination, and low-cost calcite (CaCO3) is supplemented to the fungal cultures
to promote fluoride precipitation, with fungal-aided mineral dissolution and reprecipitation
holding the released fluorine. $470,000 requested, completion date 2030-06-30. A proposal
seeking funding; funding outcome VOID.
LCCMR Proposal 2027-073, "Hybrid Deconstruction of Persistent PFAS Toward Complete
Mineralization", Xiaowen Chen, University of Minnesota CFANS; Jiwei Zhang leads the fungal
activity · V-full

Note that this proposal reaches the calcium stage through calcite dosed to a fungal culture,
which is the microbes-to-calcium join of section 3, unrun and here proposed rather than shown.

## 5. What this adds to the hot-processes record

The gap recorded there was a fluorine count that closes with PFAS going in. **Two now exist,
both outside fire**: pressurized hot water at 240 C in sludge, and room-temperature ball
milling. For fires the count is still VOID. The hot-water result says the calcium that holds
the fluorine is calcium already in the matrix, as hydroxyapatite, at 240 C. If a cement kiln's
lime bed could be sampled for CaF2 the same way, that is the measurement that would close the
fire version. PROPOSED, nobody has done it.

## Not checked

Full texts behind paywalls beyond publisher abstracts (the 81% paper, the hot-water paper,
the plasma paper); the PNAS full text, twice rate-limited, so the combined-versus-alone
percentages; the SERDP Phase I report PDF, fetch refused, so the series fluorine count; the
content of the A6 dispute; the primary paper behind the review's photocatalysis-fungal
90/60 figure; the proposal's funding outcome; whether a 2026-27 preprint has since run all
three stages together.
