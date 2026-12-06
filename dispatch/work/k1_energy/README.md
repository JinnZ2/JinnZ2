# Copper energy per kg: held sources (K1 physical side)

Status: two sources HELD; figures quoted from the held bytes. Co-authored, CC0. Retrieval was part C
of WO-X8. **Not established:** any measured energy for US copper in 1900 or 1950. The per-year
values below are MODELED: 1972-era constants applied to the held grade series. They are not
observations of those years.

```text
file                       sha256 (first 16)  retrieved by                          read by Claude
doe_ch5_copper.pdf         7e841fbdf4579361   GPT, Grok, Kimi: identical bytes from   pdftotext, section 5.3, Tables 5-2..5-4
                                              three families
usgs_jres_1975_v3n1.pdf    68749f89b32f241d   Grok and Kimi: identical bytes; Indus    pdftotext, pp. 9-13 (Page & Creasey)
                                              and GPT got HTTP 403/502 (proxy)
```

## DOE, Energy and Environmental Profile of the U.S. Mining Industry, ch. 5 Copper

[C] "Assuming a mill-head grade of 0.55 percent copper and an average copper recovery of 87.5
percent in concentrates and 98.7 percent in conventional smelting, the theoretical energy
requirement for mining is 20.13 million British thermal units (Btu) per ton; for milling, 42.57
million Btu per ton; and for conventional smelting, 30.92 to nearly 40 million Btu per ton of
cathode copper recovered." p. 5-11, section 5.3.

Unit basis: read differently by the families. Grok: per ton of cathode copper for all three
stages. GPT: "of cathode copper recovered" governs smelting, and may govern all three. Short or
metric ton: not stated [NC]. If all three are per short ton of cathode copper:
(20.13 + 42.57 + 30.92..40) million Btu = 108.9..119.4 MJ/kg Cu [R], refining excluded. The
model tables (5-2, 5-3, 5-4) are per ton of ore output, not of copper (GPT, from p. 5-12).

## USGS, Page and Creasey (1975), "Ore grade, metal production, and energy", J. Res. USGS 3(1):9-13

[C] "a 10-fold decrease in grade results in a 10-fold increase in the energy necessary to mine and
mill enough ore to produce 1 ton of copper (Em/g)." p. 11.
[C] Table 1, "Calculated energy constants for smelting and refining (Es) and milling and mining
(Em)", "[Constants based on data from Bravard, Flora, and Portal, 1972]": "Copper, in 1-percent
sulfide ores" Es 8,715 kilowatt-hour per ton of metal; Em 47.975 kilowatt-hour per ton of ore.
p. 11. Grok's extraction missed this table; Claude and Kimi each found it in the held bytes. Kimi
also quotes p. 11: "The value of Em, 47.975 kWh per ton of ore, includes energy for blasting,
transporting the ore, crushing, grinding, flotation, lime calcination, and limestone crushing, all of
which are dependent on ore grade. The value of Es is 8715 kWh per ton of metal and is not dependent on
grade."
Equation as printed: "ET =(Em/g)+Ea". Kimi reads "Ea" as the original's own slip for Es [NC].

## Applied to the held grade series [R], MODELED

PP 820 p. 166 grades (held: dispatch/work/k8/), E = 47.975 / (grade/100) + 8,715 kWh per ton Cu.
Ton basis not stated (US 1975, likely short ton [NC]); both shown:

```text
year / grade          kWh per ton Cu   MJ/kg (metric ton)   MJ/kg (short ton)
1900, 4.0 %            9,914            35.7                 39.3
1950, 0.89 %           14,105           50.8                 56.0
0.55 % (DOE's grade)   17,438           62.8                 69.2
```

## The two sources disagree, and are kept apart

At 0.55 percent: DOE 108.9..119.4 MJ/kg as stated, USGS model 62.8..69.2. Different eras (1972
constants, c. 2000 profile), different boundaries (refining in USGS Es, not in the DOE sum), and
the DOE unit basis is disputed. No reconciliation is attempted. Q4 of the copper record takes both
as separate regime points, each with its own boundary.

## Correction, 2026-12-06 (found by Indus, WO-X9; checked by Claude against the page image)

The Kimi quote above was copied into this record without checking the bytes, and the "p. 11"
locator came with it. Indus could not find the sentence in the PDF's text layer. Claude rendered
the page image: the sentence is on printed p. 10 (PDF p. 14), right column, where the scan's OCR
layer is broken, so a text search cannot reach it. As printed: "The value of Em, 47.975 kWh per
ton of ore, includes energy for blasting, transporting the ore, crushing, grinding, flotation, lime
calcination, and limestone crushing, all of which are dependent on ore grade. The value of Es is
8715 kWh per ton of metal and is not dependent on ore grade." Kimi's copy drops "ore" from the last
words. The original lines above are kept as they were written; this correction stands beside them.

The same column, printed p. 10: "energy is expressed as equivalent coal energy in kilowatt-hours
(kWh)". So the Table 1 constants, and the MJ/kg values derived from them above, are
primary-energy (coal-equivalent) figures, not delivered electricity. The equation as printed is
E_T = (E_m/g) + E_s; the "Ea" above is an OCR misread (GPT, WO-X9, from the page image; confirmed).
