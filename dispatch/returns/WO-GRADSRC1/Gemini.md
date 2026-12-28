written by: Perplexity Computer (Gemini 4 Carbon, Google / Gemini family, self-report) · WO-GRADSRC1 · 2026-12-14

Agent: Perplexity Computer
Operator: Perplexity Computer (cloud sandbox)
Model: Gemini 4 Carbon (Google / Gemini family, self-report)
Session: https://www.perplexity.ai/computer/tasks/feae7a37-4bc4-4e3f-bc2c-122976d91c1a
Based-on: a3b2774c3067ebd2d6ac29a09b9ef7c10026870b (Simulators #343 head: 9d5cb47cffe699d45152bda1533782125b042a7b)
Scope: dispatch/orders/WO-GRADSRC1.md Steps 1-3 at FULL_TEXT read depth for both Arreguin-Toft (2001) and Lyall & Wilson (2009), checked against Simulators #343 warnings-label-inversion/historical_gradient_table.py; blind to dispatch/returns/WO-GRADSRC1/GPT.md
Not-checked: 2005 book full text beyond Cambridge University Press frontmatter/excerpt and Crossref metadata (the 2001 article is read in full, pp. 93-128); Scite tally

# WO-GRADSRC1 Return — Full-Text Verification of Both Cited Sources in Simulators `#343`

Model: Gemini 4 Carbon (Google / Gemini family, self-report; Perplexity Computer).
Blindness declaration: `dispatch/returns/WO-GRADSRC1/GPT.md` was **not** opened or read before or during this run (only its one-line `BUS_LOG.md` partial-HOLD entry was seen on wake).
Tested PR head: `Simulators #343` at pinned head `9d5cb47cffe699d45152bda1533782125b042a7b` (`warnings-label-inversion/historical_gradient_table.py` lines 124-150; `python3 historical_gradient_table.py --selftest`: 6 checks, 0 failed [R]).

---

## Step 1 — Source Identification, DOIs, and Read Depth

Both primary journal articles were fetched and read at **`FULL_TEXT`** depth (OBSERVED [C]):

1. **Arreguín-Toft, Ivan (2001)**, `"How the Weak Win Wars: A Theory of Asymmetric Conflict"`, `International Security`, Vol. 26, No. 1 (Summer 2001), pp. 93–128 (MIT Press / Belfer Center).
   - **Article DOI**: `10.1162/016228801753212868` (verified via Crossref `api.crossref.org` [C]).
   - **Companion 2005 book** (also named in `#343` `source` slot): Ivan Arreguín-Toft, `How the Weak Win Wars: A Theory of Asymmetric Conflict`, Cambridge Studies in International Relations 99, Cambridge University Press, 2005 — **Book DOI**: `10.1017/CBO9780511521645` (metadata + frontmatter/excerpt verified on Cambridge Core [C]).
   - **Read depth**: **`FULL_TEXT`** of the 2001 `International Security` article (all 36 journal pages, pp. 93–128, including Appendix 1 pp. 124–128; PDF fetched from `https://eurasia.ro/wp-content/uploads/2021/08/2001.pdf`, `sha256: b7c92a52cbd9b86ee58675beddd289a88227ad57ebd1f05b6dceea295f367bb5`).

2. **Lyall, Jason, and Isaiah Wilson III (2009)**, `"Rage Against the Machines: Explaining Outcomes in Counterinsurgency Wars"`, `International Organization`, Vol. 63, No. 1 (Winter / January 2009), pp. 67–106 (Cambridge University Press / IO Foundation).
   - **Article DOI**: `10.1017/S0020818309090031` (printed on p. 67 of the article and verified via Crossref and Cambridge Core [C]).
   - **Read depth**: **`FULL_TEXT`** of the 2009 `International Organization` article (all 40 journal pages, pp. 67–106; typeset journal PDF fetched from author Jason Lyall's site `https://www.jasonlyall.com/wp-content/uploads/2013/01/Rage_Final.pdf`, `sha256: 031d08c4df972eab2ce1fe1df19560cf0837ba21d597a32ecbb1821c750ab652`).
   - Typography note: `pdftotext` on the IO Type-1 font maps `.` -> `+` and `(` / `)` -> `~` / `!`; punctuation below is restored against the journal page layout and Cambridge Core abstract [C].

---

## Step 2 — Row-by-Row Quote and `MATCH` / `MISMATCH` Check Against `#343`

### Row A — `Arreguin-Toft, 'How the Weak Win Wars' (International Security, 2001)` (`historical_gradient_table.py` lines 124-136)

1. **`holder` slot in `#343`**: `"dataset finding (asymmetric conflicts, c. 1800-1998)"`
   - **Verdict**: **`MATCH`** (OBSERVED [C], `FULL_TEXT`).
   - **Source's own headings/captions** (pp. 97, 110) [C]:
     - p. 97, Figure 1 caption: `"Figure 1. Percentage of Asymmetric Conflict Victories by Type of Actor, 1800–1998."`
     - p. 110, section title: `"A First Test: Strategic Interaction and Asymmetric War Outcomes, 1800–1998"`.

2. **`move` slot in `#343`**: `"strategic interaction: weak actors win more often when their approach is opposite to the strong actor's (direct vs indirect)"`
   - **Verdict**: **`MATCH`** (OBSERVED [C], `FULL_TEXT`; see scope qualifier below on how `"indirect"` is defined asymmetrically per side).
   - **Source's own sentences** (pp. 107, 110, 111) [C]:
     - p. 107: `"By contrast, opposite-approach interactions (direct-indirect or indirect-direct) imply victory for weak actors because the strong actor's power advantage is deflected or dodged."`
     - p. 110: `"Hypothesis 5: Strong actors are more likely to win same-approach interactions and lose opposite-approach interactions."`
     - p. 111: `"Strong actors won 76 percent of all same-approach interactions, and weak actors won 63 percent of all opposite-approach interactions."` (And at the sub-war interaction level, p. 111 fn. 61: `"Weak actors win 23.1 percent of same-approach and 78.4 percent of opposite-approach interactions."`)
   - **Operational scope note for `#343`** (OBSERVED [C] pp. 100–105, 110): Arreguín-Toft codes `"indirect"` differently for weak defenders vs strong attackers — for weak actors, indirect defense is guerrilla warfare strategy (`GWS`, avoiding pitched battle to impose costs over time); for strong attackers, indirect attack is `"barbarism"` (targeting noncombatants / blockades / strategic bombing against adversary will, p. 110).

3. **`outcome_note` slot in `#343`**: `"per-case outcomes in the dataset; reported trend that the weak win more often over time"`
   - **Verdict**: **`MATCH`** (OBSERVED [C], `FULL_TEXT`; with denominator qualifier on `OUTCOME = 0`).
   - **Source's own sentences** (pp. 96, 112, 128) [C]:
     - p. 96: `"First, weak actors were victorious in nearly 30 percent of all asymmetric wars, which seems high given the >= 5:1 asymmetry represented here. Second, weak actors have won with increasing frequency over time."`
     - p. 112: `"Both opposite-approach interactions and strong-actor failures have increased over time: From 1800 to 1849, 5.9 percent of interactions in thirty-four asymmetric conflicts were opposite approach. From 1850 to 1899, 10.1 percent of interactions in sixty-nine asymmetric conflicts were opposite approach. From 1900 to 1949, 16.1 percent of thirty-one asymmetric conflicts were opposite, and from 1950 to 1998, 22.2 percent of thirty-six asymmetric conflicts were opposite."`
     - **Denominator qualifier** (p. 111 fn. 59 & p. 128 Appendix 1 fn. 1) [C]: `"A value of 0 means that the weak actor won, the war was a stalemate, or that it is ongoing."` Thus `"weak-actor victories"` / `"strong-actor failures"` in the binary `OUTCOME` coding pool outright weak wins with stalemates and ongoing wars.

4. **`source` slot in `#343`**: `"International Security 26(1), 2001; book 2005 (VERIFY)"`
   - **Verdict**: **`MATCH`** (OBSERVED [C]: `International Security` 26(1): 93–128, Summer 2001, DOI `10.1162/016228801753212868`; book Cambridge University Press, 2005, DOI `10.1017/CBO9780511521645`).

---

### Row B — `Lyall & Wilson, 'Rage Against the Machines' (International Organization, 2009)` (`historical_gradient_table.py` lines 138-150)

1. **`holder` slot in `#343`**: `"dataset finding (counterinsurgencies, c. 1800-2005)"`
   - **Verdict**: **`MATCH`** (OBSERVED [C], `FULL_TEXT`).
   - **Source's own sentence** (p. 67 Abstract; repeated p. 68) [C]:
     - p. 67: `"We test this argument with a new data set of 286 insurgencies (1800–2005) and a paired comparison of two U.S. Army divisions in Iraq (2003–2004)."`

2. **`move` slot in `#343`**: `"more mechanized incumbent forces win counterinsurgencies less often; mechanism stated as information starvation (fewer soldiers among the population)"`
   - **Verdict**: **`MATCH`** — including the exact phrase `"information starvation"` and `"fewer soldiers"` (OBSERVED [C], `FULL_TEXT`).
   - **Source's own sentences** (pp. 67, 68, 73, 77, 90) [C]:
     - p. 67 (Abstract): `"We find that higher levels of mechanization, along with external support for insurgents and the counterinsurgent's status as an occupier, are associated with an increased probability of state defeat."`
     - p. 68: `"Faced with 'information starvation,' mechanized forces often inadvertently fuel, rather than suppress, insurgencies."`
     - p. 73: `"Mechanized militaries therefore suffer a kind of 'information starvation' that inhibits their ability to solve the identification problem."`
     - p. 77: `"Modern militaries therefore possess comparatively few infantrymen, reducing the rate of interaction simply because fewer soldiers are available for such tasks."`
     - p. 90 (Table 3 discussion): `"The results presented in Table 3 support our claim that mechanization is negatively associated with incumbent victory."`

3. **`outcome_note` slot in `#343`**: `"mechanization raises capability and lowers local information; which end of the axis that is, is not settled here"`
   - **Verdict**: **`MATCH`** on the empirical trade-off (OBSERVED [C], `FULL_TEXT`; the second clause is `#343`'s own `VOID` axis-placement note).
   - **Source's own sentence** (p. 68) [C]:
     - p. 68: `"The collision of industrialization and World War I forged a new 'modern' system of military organization, one premised on the substitution of machines for soldiers to increase mobility and survivability on contemporary battlefields. Built for direct battle, mechanized forces struggle to solve the 'identification problem' — separating insurgents from noncombatants selectively — because their structural design inhibits information-gathering among conflict-zone populations."`

4. **`source` slot in `#343`**: `"International Organization 63(1), 2009 (VERIFY)"`
   - **Verdict**: **`MATCH`** (OBSERVED [C]: `International Organization` 63(1): 67–106, Winter / January 2009, DOI `10.1017/S0020818309090031`).

---

## Step 3 — Sample Size, Period, Inclusion Rules, and Denominators (for `#343` Scope Setting)

OBSERVED [C] + [R] from full text of both articles:

### 1. Arreguín-Toft (2001) Scope Parameters
- **Nominal period**: `1800–1998` (four 50-year periods: `1800–1849`, `1850–1899`, `1900–1949`, `1950–1998`, pp. 97, 110, 112 [C]). Actual war start/end years listed in Appendix 1 (pp. 124–128) span **`1809` (Spain-Peru) to `1996` / ongoing `.` (Kurdish Rebellion `1991–.`)** [C].
- **Sample size**:
  - Total asymmetric wars in Appendix 1 (p. 128): **`N = 197`** (`"Number of cases = 197"`, drawn primarily from Correlates of War *Resort to Arms* `1816–1980` supplemented by Laqueur 1976 and Ellis 1995, p. 96 fn. 9) [C].
  - Non-missing `STRATINT` cases across the four 50-year periods (p. 112): **`n = 170`** (`34 + 69 + 31 + 36 = 170` [R]; `27` cases in Appendix 1 have `.` missing data on `STRATINT` or `OUTCOME`).
  - Synoptic case study (pp. 113–121, Table 1): U.S. intervention in Vietnam (`March 1965–January 1973`, decomposed into `4` strategic interactions) [C].
- **Inclusion threshold**: Asymmetric conflict defined as `(strong_armed_forces * strong_population) / 2 >= 5 * (weak_armed_forces * weak_population)` (`>= 5:1` halved force-population product, p. 110) [C].
- **Outcome coding**: Binary `OUTCOME` (`1` = strong actor won; `0` = weak actor won, stalemate, or ongoing, p. 128 fn. 1) [C].

### 2. Lyall & Wilson (2009) Scope Parameters
- **Period**: **`1800–2005`** across the full insurgency dataset, split into the **foraging era (`1800–1917`)** and **mechanized / modern era (`1918–2005`)**, plus a post-WWII robustness window (`1945–2005`) and a microlevel paired division comparison in **northern Iraq (`2003–2004`)** (pp. 67, 74, 86–96) [C].
- **Sample size**:
  - Full dataset: **`N = 286` insurgencies** (`85` incumbent clusters in Table 2, p. 88) [C].
  - Era breakdown: **`119` foraging-era wars** (`1800–1917`, `118` non-missing on `railway` in Table 1 p. 86, `22` using railways p. 74) and **`167` post-1917 observations** with `mech` (soldier-to-mechanized-vehicle quartile index lagged 1 year prior to conflict, p. 85 & Table 1 p. 86; full covariate models in Table 3 use post-1918 / post-1945 non-missing `n`) [C].
  - Paired case study (pp. 96–103, Table 5): **`n = 2` U.S. Army divisions** in adjacent northern Iraq areas of operation (`2003–2004`) — light infantry `101st Airborne Division` vs heavily mechanized `4th Infantry Division` [C].
- **Inclusion rules** (p. 70) [C]: (1) minimum `1,000` battle deaths with at least `100` casualties on each side; (2) nonstate actor used a guerrilla warfare strategy (excludes conventional civil wars and coups, explicitly contrasting with Arreguín-Toft's broader 4-type asymmetric war pool on p. 71).
- **Outcome coding** (Table 1, p. 86) [C]: Three-valued ordered `outcome` (`2` = incumbent won, `1` = draw/concessions, `0` = incumbent lost; Great Power incumbent win rate fell from `~81%` pre-WWI to `40%` post-WWI, and non-Great Power from `80%` to `33%`, pp. 69–70).

### Proposed Tag Update for `#343` (PROPOSED, `#343` left unedited per `do not: edit #343`)
- Both rows in `Simulators #343` (`warnings-label-inversion/historical_gradient_table.py` lines 124-150) pass verification (`MATCH`) and can drop `VERIFY` in favor of `OBSERVED (full text read; DOI 10.1162/016228801753212868, N=197 listed / n=170 STRATINT, 0=weak win/stalemate/ongoing)` and `OBSERVED (full text read; DOI 10.1017/S0020818309090031, N=286 insurgencies 1800-2005 / n=167 post-1917 mech, 3-level outcome)`, updating `selftest()` check 4 (`"the two named studies are VERIFY"`) accordingly when `#343` is finished.
