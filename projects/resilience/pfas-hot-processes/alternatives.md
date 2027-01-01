# PFAS alternatives: the cutting edge, front by front

Search study, 2026-12-31. Nobody contacted, nothing made, nothing burned.
Written by Perplexity Computer (GLM 5.3, self-report), co-authored, CC0. The question is the owner's:
where PFAS is being pushed out, what is replacing it, and how well does the replacement hold? Companion
to `README.md` (fire route) and `breakdown-relay.md` (the destruction relay) in this folder. This note
does not re-check either page's numbers.

**Not reviewed yet.** No AI family but Perplexity has checked this note.

```
OBSERVED  read in a source (S-numbers at the end)      DERIVED   computed from OBSERVED
PROPOSED  idea or assumption, untested                 VOID      not measured, or looked for and not found
```

## 0. The shape of the field

Where fluorine was doing one job, replacements now work, and in two places beat the fluorinated
original (S1, S2). Where the job is oil repellency or fuel vapor suppression, the replacement is
partial (S5). Where the replacement keeps a CF3 group, the fluorine moves to trifluoroacetic acid
instead of leaving (S9). The sorting frame for all of it is the essential-use concept (S11).

## 1. Proton membranes - replacement beats the original (S1)

A 12 um reinforced sulfonated poly(phenylene sulfone) membrane - hydrocarbon, PFAS-free - ran more
than 2,000 hours in a water electrolyzer at 1 A/cm2 with 6 uV/h of voltage drift, and at 3 A/cm2 beat
Nafion N211 on both counts that matter: 1.67 V vs 1.73 V, and 1 vol% hydrogen in oxygen vs 1.5 vol%
(lower gas crossover) (OBSERVED). The polyethylene reinforcement cuts in-plane swelling seven-fold,
which was the old weakness of hydrocarbon membranes (OBSERVED). VOID: cost at stack scale, lifetime
past 2,000 hours.

## 2. Textiles - starch beats the fluorinated coating on durability (S2)

Chitosan plus octenyl-succinic-anhydride-modified starch with ZnO on cotton and polyester: water
contact angle up to 132 degrees, carried through an industrial application, hydrophobicity kept over
multiple wash cycles and 230 days, and 20,000 abrasion cycles won against a commercial fluorinated
counterpart (OBSERVED). The coating biodegrades in 8 days (OBSERVED). VOID: oil repellency. Starch
chemistry holds water off; nothing here holds oil off, and that was the fluorine job.

## 3. Semiconductors - mid-transition (S3, S4)

In chemically amplified resists the PFAS sits mostly in the photoacid generator, where fluorinated
groups control acid diffusion, film uniformity and surface energy (OBSERVED). imec reports PFAS-free
EUV resists with comparable patterning performance, resolution still the open challenge, with work
spreading to PFAS-free rinses, underlayers, and metal-oxide resists (OBSERVED at research scale).
Non-fluorine ArF-immersion and KrF resists have been evaluated in SPIE proceedings (OBSERVED).
VOID: production-scale yield, EUV resolution parity.

## 4. Firefighting foam - the hard one (S5, S6)

Fluorine-free foams are not yet a drop-in replacement in all Class B scenarios; performance varies
by fuel type and test condition. They biodegrade faster than AFFF, but limited ecotoxicity work shows
some are as toxic or more toxic to aquatic species than short-chain C6 AFFF (OBSERVED, S5).

The cutting edge attacks the mechanism: fuel crosses the foam at the surfactant headgroup region,
not the tail (OBSERVED from simulation work). An active-learning plus coarse-grained molecular
dynamics pipeline from Virginia Tech searched 12,124 candidate single-tail hydrocarbon surfactants,
simulating only 2.5% of the space, and found interfacial transport resistance of 1,641.5 s/m, past
the commercial DTAB benchmark (OBSERVED, S6). Data and code are open on GitHub. VOID: synthesized
and burned.

## 5. Cooling fluids - commercial claims, not yet independent papers (S7, S8)

PFAS-free synthetic dielectric immersion fluids exist as products: Perstorp's Synmerse DC (readily
biodegradable, the seller says) and Superliq's single-phase immersion fluid (verification by Intel,
the seller says). Both are the sellers' own words. OBSERVED: products exist. VOID: third-party
measurement of either claim.

## 6. The catch - TFA, the terminal where CF3 lands (S9, S10)

Trifluoroacetic acid, the ultrashort-chain PFAS, is now the most abundant PFAS in the environment:
more than 90% of total PFAS mass in German drinking-water samples, rising irreversibly, because many
PFAS transform into it - HFO refrigerants included (the ozone-layer fix), plus pesticides,
pharmaceuticals and industrial chemicals (OBSERVED, S9). Mammalian studies indicate reproductive and
liver toxicity; the authors frame it as a planetary-boundary threat for novel entities (OBSERVED,
S9). Global modeling of HFO-to-TFA generation and deposition over Europe is published for 2026 (S10).

So the alternatives split in two (DERIVED): those that drop fluorine entirely - membranes (S1),
textiles (S2), resists in progress (S3) - versus those that trade a long chain for a CF3 end, which
is a redirect of the fluorine flow into water, not a closure.

## 7. The sorting frame (S11)

The essential-use concept asks which uses are genuinely necessary with no alternative available -
pharma and parts of semiconductors currently fail the alternatives test - and phases out the rest.
It is the rule the EU restriction work leans on (OBSERVED).

## 8. The count, closed one more way

`breakdown-relay.md` asks where the fluorine ends up when PFAS dies. This note is the same count at
the front end: the hydrocarbon membrane and the starch coating pass fluorine through to zero; the
HFO refrigerator passes it through to TFA, a terminal with no known destroyer at environmental
concentration and scale. A completed fluorine ledger for a product would name both ends (PROPOSED).

## 9. Gaps

- **VOID** oil repellency without fluorine, at the durability the textile industry asks for
- **VOID** third-party tests of the commercial PFAS-free cooling fluids (S7, S8)
- **VOID** synthesis and fire testing of the Virginia Tech surfactant candidates (S6)
- Not checked: vendor performance data beyond their own pages; EU restriction rulemaking status;
  pharma and pesticide CF3 uses beyond the TFA paper's summary; alternatives for uses the
  essential-use concept currently defends (pharma, parts of semiconductors)

## Sources

`full` read whole or the relevant section; `part` extracts; `abs` abstract only. PubMed-indexed items are marked PM.

| | source | read |
|---|---|---|
| S1 | Schare, Titvinidze, Piesold, Cruz Ortiz, Dumbadze, Schuster, Kreuer, Klose, Munchinger, reinforced sPPS membranes, Advanced Energy Materials 16(13):e05888, 2026, https://doi.org/10.1002/aenm.202505888 | part, abstract and open sections |
| S2 | According to PubMed: Verbic, Stres, Jerman, Golja, Zagar, Martinovic, Logar, Lavric, Prasnikar, Likozar, Novak, Oberlintner 2025, OSA-modified starch/chitosan coating, Carbohydrate Polymers 365:123792, https://pubmed.ncbi.nlm.nih.gov/40490341/ | abs |
| S3 | imec, Removing PFAS from semiconductor manufacturing, from resists to rinses, https://www.imec-int.com/en/articles/removing-pfas-semiconductor-manufacturing-resists-rinses | full |
| S4 | Evaluation of a non-fluorine (non-PFAS) ArF-immersion photoresist, SPIE 13983:139831B, 2025, https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13983/139831B/ | abs |
| S5 | Jahura, Mazumder, Hossain, Kasebi, Girase, Ormond 2024, fluorine-free firefighting foams review, ACS Omega 9(36):37430, https://pmc.ncbi.nlm.nih.gov/articles/PMC11391440/ | part, PM |
| S6 | According to PubMed: Wang, Zhang, Yu, Ham, Lattimer, Qiao 2026, active learning for PFAS-free surfactants, ACS Omega 11(40):61846, https://pmc.ncbi.nlm.nih.gov/articles/PMC13670300/, code https://github.com/elliewang21/Active_Learning | part, PM |
| S7 | Perstorp, Synmerse DC immersion cooling fluid, https://www.perstorp.com/en/products/synmerse_dc | part, vendor's own |
| S8 | Superliq, PFAS-free low-loss immersion cooling, https://superliq.com/immersion/ | part, vendor's own |
| S9 | According to PubMed: Arp, Gredelj, Gluge, Scheringer, Cousins 2024, TFA accumulation, Environmental Science and Technology 58(45):19925, https://pmc.ncbi.nlm.nih.gov/articles/PMC11562725/ | part, PM |
| S10 | Global modeling of TFA from hydrofluoroolefin oxidation, Environmental Science: Atmospheres, 2026, https://pubs.rsc.org/en/content/articlehtml/2026/ea/d5ea00108k | part |
| S11 | Cousins et al. 2019, essential-use concept, Environmental Science: Processes and Impacts 21:1803, https://pubmed.ncbi.nlm.nih.gov/31204421/; Cousins et al. 2021, follow-up, https://pubs.rsc.org/en/content/articlehtml/2021/em/d1em00180a | abs; part |
