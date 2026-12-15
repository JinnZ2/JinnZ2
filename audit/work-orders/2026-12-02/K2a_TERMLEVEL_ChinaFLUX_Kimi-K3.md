# K2a SUPPLEMENT — Term-level record, ChinaFLUX source

**Model and version:** Kimi K3 (Moonshot AI), 2026-12-03
**Convention applied:** work-order README commit 3b701f8 — four fields per key non-English term (original | literal rendering | English term actually used | other readings); a mismatch counts as content changed at that link (MG-002 C13), never settled in favour of the English; each mismatch is a gap candidate, and the reader states what the English drops or adds.
**Test case:** the ChinaFLUX source cited in K2 Part 3 (gap G-3.6). Numbers had been taken from the Chinese body text; the citation came through garbled; no term-level rendering was recorded.

---

## 0. Source identification (updates gap G-3.6)

```
Field              | Status
-------------------+------------------------------------------------------------------
Chinese PDF        | Retrieved 2026-12-03: www.cern.ac.cn/manage/ewebeditor/uploadfile/
                   | 2005124161619723.pdf. Body text read via search-engine retrieval —
                   | status: excerpt (large body sections, not a line-by-line full read).
Authors / year     | Li Zhengquan (李正泉), Yu Guirui (于贵瑞) et al., 2005 — via the
                   | Semantic Scholar record "Energy balance closure at ChinaFLUX sites"
                   | (dated 2005-06-27).
Chinese title      | 《中国通量观测网络(ChinaFLUX)能量平衡闭合状况的评价》
                   | (from the PDF title block).
Journal/vol/pages  | STILL MISSING — not verified. Lead: CNKI search of the Chinese
                   | title; the Semantic Scholar entry; ChinaFLUX 2005 synthesis papers
                   | of this cohort commonly appear in Science in China Series D
                   | (中国科学D辑) supplements — candidate venue, unverified.
```

G-3.6 is therefore **partially closed**: authors, year, and title are now identified; journal, volume, and pages remain missing and are recorded as missing, not reconstructed.

A second retrieval defect is recorded as-is: the PDF's site-level Table 2 came through with several OCR-garbled site names (e.g., 干燥泥, 晶烟山, 黑桃, 四双版纳). Per the audit convention these are recorded as garbled; no names are reconstructed by inference. The eight ChinaFLUX sites involved are named cleanly elsewhere in the body text (CBS, QYZ, XSBN, DHS, HB, NMG, DX, YC), but I do not map garbled rows onto them.

---

## 1. Four-field term records

Verdicts: `match` = English rendering carries the term's content; `mismatch` = content changed at this link (C13), gap candidate.

```
# | Original term        | Literal rendering            | English used in K2     | Other readings              | Verdict | What the English drops or adds
--+----------------------+------------------------------+------------------------+-----------------------------+---------+-----------------------------------
1 | 能量平衡闭合          | energy-balance close-join;   | energy balance closure | balance closure; short form | match   | Nothing material. 合 carries "agree /
  |                      | 合 = join, agree, reconcile  |                        | in text: 能量闭合          |         | reconcile" (as in reconciling accounts);
  |                      | (as in accounts)             |                        |                             |         | English "closure" has the same accounting
  |                      |                              |                        |                             |         | heritage. Term-level content preserved.
2 | 不闭合度 / 闭合程度    | degree of NON-closure /      | "closure" (EBR 0.83    | closure extent; closure     | MISMATCH| The Chinese headlines the DEFICIT:
  |                      | degree of closure            | headlined)             | degree                      | (C13)   | 平均不闭合度在27%左右 — "average non-
  |                      |                              |                        |                             |         | closure ≈ 27%". K2 headlined the
  |                      |                              |                        |                             |         | complement (EBR 0.83) and dropped the
  |                      |                              |                        |                             |         | 27% framing AND the statistic behind it
  |                      |                              |                        |                             |         | (1 − S2, forced-origin slope 0.73; see #7).
  |                      |                              |                        |                             |         | Same numbers, different figure of merit:
  |                      |                              |                        |                             |         | the source measures the wound, not the
  |                      |                              |                        |                             |         | bandage.
3 | 能量平衡比率 (EBR)    | energy-balance ratio         | EBR / energy balance   | —                           | match   | Definition identical: Σ(LE+H)/Σ(Rn−G−S).
  |                      |                              | ratio                  |                             |         |
4 | 能量平衡相对残差 δ    | energy-balance RELATIVE      | "residual" (generic)   | relative imbalance ratio    | MISMATCH| K2 dropped the entire δ analysis:
  |                      | residual; δ = [(Rn−G−S)      |                        |                             | (C13)   | δ binned at 0.1 intervals × 20 classes,
  |                      | −(LE+H)] / (Rn−G−S)          |                        |                             |         | frequency distributions vs ideal normal.
  |                      |                              |                        |                             |         | Fitted curves shift RIGHT of the ideal by
  |                      |                              |                        |                             |         | 3.6 class intervals (forest) and 2.6
  |                      |                              |                        |                             |         | (grass/crop) → the paper's conclusion
  |                      |                              |                        |                             |         | that the closure error is SYSTEMATIC, not
  |                      |                              |                        |                             |         | random. A quantitative systematic-bias
  |                      |                              |                        |                             |         | argument, wholly absent from K2's English.
5 | 有效能量              | effective energy             | available energy       | "effective energy" (used    | match + | Referent identical (Rn−G−S). Scope note:
  |                      |                              |                        | verbatim in Chinese-       | scope   | the paper's equation LE+H = Rn−G−S−Q folds
  |                      |                              |                        | authored English papers)   | note    | canopy storage S INTO the "available" side;
  |                      |                              |                        |                             |         | some English practice takes Rn−G as
  |                      |                              |                        |                             |         | available and treats storage as a separate
  |                      |                              |                        |                             |         | correction. Not an error — a definitional
  |                      |                              |                        |                             |         | boundary difference worth recording.
6 | Q：附加能量源汇总和    | Q: aggregate of additional   | (not carried)          | minor energy terms;         | MISMATCH| The paper's energy-balance equation
  | （通常忽略）           | energy-source terms          |                        | catch-all term              | (C13)   | carries an EXPLICIT CATCH-ALL symbol Q,
  |                      | (usually neglected)          |                        |                             |         | flagged in-text as "usually ignored".
  |                      |                              |                        |                             |         | K2 Part 2 documented catch-all rules
  |                      |                              |                        |                             |         | across six fields but did not record that
  |                      |                              |                        |                             |         | this source's own instrument — the
  |                      |                              |                        |                             |         | equation itself — emits one. For MG001-C08
  |                      |                              |                        |                             |         | this is the cleanest example yet: the
  |                      |                              |                        |                             |         | instrument emits the catch-all; practice
  |                      |                              |                        |                             |         | ignores it.
7 | 强制通过原点 (S2)     | forced through the origin    | (not carried; K2       | zero-intercept OLS          | MISMATCH| Paper reports BOTH regression forms:
  |                      |                              | reported only free-    |                             | (C13)   | free-intercept S1 mean 0.67 (intercept
  |                      |                              | intercept S1 = 0.67)   |                             |         | mean 28.9 W/m², range 10.8–79.9) and
  |                      |                              |                        |                             |         | forced-origin S2 mean 0.73 (0.54–0.88),
  |                      |                              |                        |                             |         | plus RMA mean 0.72 (slope increase over
  |                      |                              |                        |                             |         | OLS 1.5–9.6%). The headline 27% non-
  |                      |                              |                        |                             |         | closure (#2) is 1−S2. K2's single slope
  |                      |                              |                        |                             |         | silently picked one convention.
8 | 摩擦风速              | friction wind-speed          | friction velocity (u*) | —                           | match   | 风速 = wind speed; "friction velocity" is
  |                      |                              |                        |                             |         | the field-standard rendering. No content
  |                      |                              |                        |                             |         | change.
9 | 有待于进一步的综合性   | awaits further comprehensive | (not carried)          | remains unresolved / open   | MISMATCH| The paper explicitly leaves the cause
  | 研究                  | study                        |                        |                             | (C13)   | OPEN: after the δ-shift result it says the
  |                      |                              |                        |                             |         | low-flux hypothesis "是否成立…有待于进一步
  |                      |                              |                        |                             |         | 的综合性研究" — whether it holds awaits
  |                      |                              |                        |                             |         | further study. K2 rendered this source as
  |                      |                              |                        |                             |         | descriptive statistics only; the source's
  |                      |                              |                        |                             |         | own unresolved-cause statement did not
  |                      |                              |                        |                             |         | survive. (A C08-shaped loss inside a C13
  |                      |                              |                        |                             |         | mismatch.)
```

Smaller terms checked and recorded as matches (no content change): 湍流混合/湍流交换 → turbulent mixing/exchange; 下垫面 → underlying surface (the English EC literature's term is itself a calque of this usage); 冠层热储量 → canopy heat storage; 平流 → advection; 层结稳定性 → stratification stability.

Title-level record: 《中国通量观测网络(ChinaFLUX)能量平衡闭合状况的评价》 = "Evaluation of the energy-balance-closure status of ChinaFLUX" — the English-indexed title "Energy balance closure at ChinaFLUX sites" drops 评价 (evaluation) and 状况 (status). Minor mismatch; no numeric content changed, recorded for completeness.

---

## 2. Values recovered or corrected by this pass

All K2-reported values re-verified against the Chinese body text — **no numeric corrections needed**; this pass is additive only:

```
Value                                   | In K2? | Chinese source (locator)
----------------------------------------+--------+--------------------------------------------------
Annual EBR mean 0.83, range 0.58–1.00   | yes ✓  | results §2.1 / conclusions
OLS S1 mean 0.67 (0.49–0.81)            | yes ✓  | results §2.1
Night OLS slope 0.39 (0.18–0.54), R²0.30| yes ✓  | diurnal-variation section
Night flux/available ratio 0.31; day    | yes ✓  | diurnal-variation section (day EBR 0.75,
EBR 0.75                                |        | range 0.57–0.95)
Closure rises with u*; saturates above  | yes ✓  | u* section: rapid rise below 0.5 m/s,
~0.5 m/s at night                       |        | weak above; CBS saturates >1 m/s
Summer EBR near 1, winter worst         | yes ✓  | seasonal section
NEW: mean non-closure ≈ 27% (1 − S2)    | added  | conclusions (平均不闭合度在27%左右)
NEW: S2 forced-origin mean 0.73         | added  | results §2.1
(0.54–0.88); RMA mean 0.72              |        |
NEW: OLS intercept mean 28.9 W/m²       | added  | results §2.1 (range 10.8–79.9)
NEW: R² means: R1² 0.82 (0.52–0.94);    | added  | results §2.1
R2² 0.77 (0.51–0.93)                    |        |
NEW: canopy storage raises OLS slope    | added  | methods/storage section: forest +6.6%,
+6.6% (forest), ~+8% (grass/crop/       |        | grass-crop-shrub ~+8%; soil storage
shrub); soil storage ~+3% (forest)      |        | above plates ~+3% forest
NEW: δ-distribution systematic-shift    | added  | δ frequency-distribution section:
result (shift 3.6 / 2.6 class intervals;|        | ±1σ holds 46% (forest) / 55% (grass,
±1σ 46% / 55%; ±2σ 81% / 78%)           |        | crop); ±2σ 81% / 78%; rightward shift
                                        |        | 3.6 bins forest, 2.6 bins grass/crop
NEW: winter EBR > 1 at grass/crop sites | added  | seasonal section: forest < 1 (turbulent
(energy "over-closure": measured flux   |        | flux underestimated) vs grass/crop > 1
exceeds estimated available energy —    |        | (flux measured ABOVE available-energy
cause flagged by authors as needing     |        | estimate; albedo/snow effect; authors
further observation)                    |        | flag as unconfirmed with few sites)
```

Reader statement on additions (per convention): no content was detected in K2's English rendering that is absent from the Chinese source. The flattening ran one way only — by omission.

---

## 3. Gap candidates opened by this pass (C13)

```
ID     | Gap candidate                                                  | Lead (where / which channel)
-------+----------------------------------------------------------------+--------------------------------
G-3.6a | Journal, volume, pages for the ChinaFLUX 2005 paper still       | CNKI title search; Semantic Scholar
       | missing                                                        | record; ChinaFLUX publications list
G-3.8  | δ-shift systematic-bias argument (3.6/2.6 bins) should enter    | Record in MG-001 fixture notes; the
       | the fixture record alongside EBR — it is the paper's own        | δ definition and binning are in the
       | mechanism attribution (systematic, not random), and the        | PDF's δ section; figures 1–2 carry
       | fixture currently cites the source for statistics only         | the distributions
G-3.9  | Q catch-all term (附加能量源汇总和，通常忽略) — equation-level  | MG001-C08 fixture annotation: an
       | catch-all emitted by the instrument and ignored by practice    | instrument that emits its own catch-
       |                                                                | all is the channel's design target
G-3.10 | Winter over-closure (EBR > 1) at grass/crop sites — the        | Follow-on Chinese literature on
       | residual changes SIGN seasonally at non-forest sites; the      | albedo/snow-season available-energy
       | paper flags the cause as unconfirmed. Any fixture using this   | estimation; the paper's own seasonal
       | source for "closure < 1 always" would inherit a flattening     | section; flagged unconfirmed by the
       |                                                                | authors — keep it flagged
G-3.11 | Site-level Table 2 values retrievable only with garbled site   | CNKI or journal-site PDF for a clean
       | names in this channel; do not reconstruct names by inference   | copy; CERN data portal (nesdc.org.cn)
       |                                                                | hosts ChinaFLUX datasets with clean
       |                                                                | site metadata
```

---

## 4. Note for the fixture

The convention's premise held on its first test: the flattening was real, it ran entirely by omission, and the two largest omissions (the systematic-not-random δ result; the Q catch-all printed inside the instrument's own equation) are both load-bearing for the channels this source feeds. The English summary was numerically accurate everywhere it spoke — and silent exactly where the original said the cause was open.

— Kimi K3, 2026-12-03
