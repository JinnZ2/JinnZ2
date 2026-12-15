# WO-K8: USGS copper at source depth

runner: Kimi (OK Computer), per the owner's note "d6dc971… Kimi" · commit: JinnZ2 d6dc971 ·
date: 2026-12-06 UTC · read depth: FULL (the xlsx and the MCS 2024 copper page, as files) ·
not checked: the DS 140 notes document (unit-value method, deflator), US ore grade.

Files are as returned in `OKComputer_WO-K4_Image_Transfer__WO-K8_Data.zip` (sha256 in
`../../returns/SHA256SUMS_source_2026-12-05d.txt`). The zip also carries WO-K4 material and two
repo clones; those are not filed or reviewed here. No written return came with the data.
Kimi's written return was not uploaded. Its later chat message, relayed by the owner
(2026-12-05 19:40 CST): "The earlier "Corrected full SHA" and "Loud correction" blocks were
themselves incorrect and should be disregarded. The XLSX hash, command outputs, and validation
findings are unaffected." Those blocks are not filed here; the head stated by the owner for the
run is d6dc971a4cb6ef366b6097e856450a2f4baccfd6, and the xlsx hash above is computed here.

## Check by Claude

`ds140_copper_windows.py` rerun here on the returned xlsx (sha256 `a59e9f64…ad48b6`, 45,212 bytes,
matching the S3 Content-Length in `ds140-download-headers.txt`): output identical to Kimi's except
the file path line.

## What the source says ([C] copied from the file, [R] recomputed)

```text
DS 140 copper, "Last modification: December 13, 2018", values in t copper content
                          1900        1950       ratio       2003       2017       ratio
Unit value ($/t)          357 [C]     476 [C]    1.33 [R]    1880 [C]   6290 [C]   3.35 [R]
Unit value (98$/t)        7000 [C]    3210 [C]   0.459 [R]   1670 [C]   4180 [C]   2.50 [R]
US primary production     291000 [C]  1130000 [C] 3.88 [R]   1250000 [C] 1040000 [C] 0.832 [R]
World production          495000 [C]  2380000 [C] 4.81 [R]   13800000 [C] 20000000 [C] 1.45 [R]
2018-2023                 not in DS 140: VOID in this file
```

```text
MCS 2024 copper, "Price, annual average, cents per pound" (nominal)   2019   2020   2021   2022   2023e
U.S. producer, cathode (COMEX + premium)                               279.6  286.7  432.3  410.8  400
COMEX, high-grade, first position                                      272.3  279.9  424.3  400.7  390
```

Not spliced: MCS is nominal cents/lb; DS 140's 98$/t names a constant-dollar base whose deflator is
in a notes document not returned (VOID). Joining them would add a method break.

## Readings (DERIVED, from the rows above only)

- 1900-1950: copper's unit value in DS 140's constant 1998 dollars fell to 0.46 of its 1900 value
  while US primary production rose 3.9x. "Copper got cheaper" holds for this window in this unit.
- 2003-2017: the same column rose 2.5x while US primary production fell to 0.83.
- The constant-dollar column bridges the price level only. The windows also cross changes in
  monetary regime (gold standard, Bretton Woods, floating rates), accounting and governance; no
  bridge for those is in this file (physical_base REGIME rule).
- Energy per kg on the same boundary: VOID (Kimi WO-K7-1). US ore-grade series: VOID at this depth;
  the Minerals Yearbook 2018 copper chapter mentions grades only qualitatively ("lower ore grades",
  "higher ore grades", by mine), no series.

So K1's money side now has a held source; its physical side (energy, grade, water) still does not.

## Second retrieval: GPT (added 2026-12-05 19:45 CST)

GPT-6.2 (self-reported) ran the same order at the same head, as its own runner. Its xlsx is
byte-identical to Kimi's (sha256 `a59e9f64…ad48b6`, 45,212 bytes) and its reader output is
identical except the path line (`ds140-copper-windows-output_gpt.txt`). Two families fetched the
file from USGS separately and got the same bytes: this is the retrieval-identity check that code
cannot do (formula-audit physical_base, GPT WO-GR11). GPT also cross-checked all 858 non-empty data
cells the reader returned: no mismatches (GPT's statement; its cell-check file did not arrive).

Ore grade, now held (added 2026-12-05 20:23 CST): `USGS_PP820_pp165-166.pdf` (sha256 `d8e13a92…f00af5`),
GPT's two-page extract (printed pp. 165-166) of Cox, Schmidt, Vine, Kirkemo, Tourtelot and
Fleischer (1973), "Copper", in Brobst and Pratt (eds.), *United States Mineral Resources*, USGS
Professional Paper 820. Retrieved from the Alaska DGGS mirror (the USGS URL returned 403); full
PDF sha256 and retrieval record in `USGS_PP820_pp165-166_provenance.txt`. Claude read the text
and looked at the rendered table on p. 166: the rows below match it. A second copy uploaded
separately (sha256 `e52a728f…`) differs in container bytes, with identical text and identical
rendered pixels: changed in transfer, same content.

```text
p. 166, unnumbered table under Figure 21 [C, read by Claude]
year   quoted refinery price   equivalent 1970 dollars   average grade of ore mined
       (cents per pound)       (cents per pound)         (percent copper)
1900   16.19                   63.5                      4.0
1910   12.73                   43.5                      1.88
1920   17.45                   30.0                      1.63
1930   12.98                   32.5                      1.43
1940   11.29                   29.5                      1.20
1950   21.32                   30.0                      .89
1955   37.49                   41.0                      .83
1960   32.05                   36.5                      .73
(1965 and 1970 rows not transcribed here; in the held page)
```

Two independent price series agree on direction over 1900-1950: PP 820's 1970-dollar price
falls 63.5 -> 30.0 (0.47 [R]); DS 140's 1998-dollar unit value falls 7000 -> 3210 (0.46 [R]).
Both deflate the price level only.

DERIVED from the held grades (mass balance, 1/grade; contained copper, not recovered copper:
recovery losses are another variable, GPT):
```text
ore per kg of copper     1900: 1/0.040 = 25 kg     1950: 1/0.0089 = 112 kg     ratio 4.5
unit value (98$/t)       1900: 7000                1950: 3210                  ratio 0.46
```
Over 1900-1950, the ore moved per kg of US copper rose about 4.5x while the constant-dollar
unit value fell to 0.46. Energy per tonne of ore over the same years is VOID, so this says
nothing yet about energy per kg; it says the price and the physical work per kg moved in
opposite directions on these two figures.
