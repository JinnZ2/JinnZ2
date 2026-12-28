#!/usr/bin/env bash
# SEALED bundle for WO-X15 (owner's sealed-build idea, voice 2026-12-07). CC0, co-authored.
# Claude's study-aperture assessment of USTR's China structural-excess-capacity report, written BEFORE any
# family sees the WO-X15 questions. Every value is CARRIED: quotes come from the WO-X13/WO-X14 returns (GPT read
# p45 and p57 through its fetch path; Kimi read fn.136 from the PDF text layer; Indus via IELP quotes). Claude has
# not opened the PDF. So every source is CARRIED and every claim stays UNTESTED (Card 07 ceiling).
# Run from the study-aperture repo root:  bash <path>/build.sh <out_dir>
set -eu
OUT=${1:?out dir}
mkdir -p "$OUT"
A="python3 assess.py"
F=$OUT/assessment_ustr_secp_china.json
U="https://ustr.gov/sites/default/files/files/Press/Releases/2026/SECP%20301%20China%20report.pdf"
rm -f "$F"
$A init --file $F --title "USTR, China's Acts, Policies, and Practices Relating to Structural Excess Capacity and Production in Manufacturing Sectors (Section 301), 2026-11-25" \
  --type EMPIRICAL --citation "$U" \
  --materials "CARRIED: quotes relayed in JinnZ2 dispatch/returns/WO-X13 and WO-X14 (GPT, Indus, Kimi). PDF not opened by Claude. No bytes held." \
  --context "Owner, voice 2026-12-07: run the trade policy through study-aperture and every tool we have; seal the findings; give the families open questions; consolidate after. Not a verdict on any country."
$A source --file $F --id S1 --location "$U" --depth CARRIED \
  --detail "relayed quotes: Sec. I.2 (meaning), Sec. F pp.28-54 (definition, indicia), p45 fn.136, p57" \
  --basis "other families' reads; Claude holds no bytes"

$A claim --file $F --id C1 --label DERIVED --support UNTESTED --grade IMPOSED --source "$U" --central \
  --text "China has structural excess capacity and production in manufacturing: capacity or production persistently in excess of the amount that would exist under market-oriented conditions, created, sustained or contributed to by government policies" \
  --evidence "Sec. F definition (via IELP 2026-11-27, Indus); p57 (GPT)" \
  --measurand "difference between observed capacity or production and a market-conditions counterfactual; the counterfactual level is not observed, so the benchmark is chosen (IMPOSED)" \
  --falsifiers "a stated counterfactual model with its parameters, run the same way on other economies, showing no persistent gap for China; or showing equal gaps where no action is taken"
$A claim --file $F --id C2 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "If consumption is taxed and production is subsidized, net exports are likely to rise." \
  --evidence "fn.136, quoting Pettis, IMF F&D Sept 2025 pp.12-13 (Kimi verified from the PDF text layer; GPT)" \
  --measurand "a mechanism (direction of net exports under a tax/subsidy pattern), not a measured quantity"
$A claim --file $F --id C3 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "This investigation is directed at the second category" \
  --evidence "Sec. I.2, after separating ordinary variations in capacity utilization from structural excess capacity (Kimi)" \
  --measurand "a scope statement: cyclical utilization (M1) set aside"
$A claim --file $F --id C4 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "governments have acknowledged the phenomenon of industrial excess capacity and production, which they at times refer to as overcapacity, without reaching consensus on the precise meaning of the terms" \
  --evidence "Sec. F (via IELP, Indus)" --measurand "a statement that the term has no agreed meaning"

$A source --file $F --id S2 --location "USTR initiation notice, structural excess capacity investigation (Federal Register, 2026-03)" --depth CARRIED \
  --detail "utilization figures relayed by Indus WO-X14" --basis "Claude holds no bytes"
$A average --file $F --id A1 --text "China industrial capacity utilization" --value 74.4 \
  --population UNDECLARED --window "2025 (75.0 in 2024)" --stationarity UNASSESSED \
  --claim C1 --source "USTR initiation notice, structural excess capacity investigation (Federal Register, 2026-03)"

$A design --file $F --check counterfactual_baseline --state CHECKED --source "$U" --error-type E3_DEFAULTED_SLOT \
  --finding "The test is a gap to 'market-oriented conditions'. In what was relayed, the counterfactual is evidenced by indicia ('a manufacturing share of GDP well above the relevant benchmark, alongside a low household consumption share, or an elevated investment share'), not computed. Which benchmark, from which economies and years: NOT_FOUND in the relayed text."
$A design --file $F --check indicator_vs_test --state CHECKED --source "$U" \
  --finding "Sec. I.2 sets cyclical utilization (M1) aside as not the test, while the initiation notice cites utilization 74.4% (2025) and 75% (2024). An indicator the report disclaims still sits in the evidence chain: a utilization rebuttal cannot meet the test, and utilization evidence cannot establish it."
$A design --file $F --check same_scale --state NOT_CHECKED --source "$U" \
  --finding "Whether the same indicia (manufacturing share vs benchmark, household consumption share, investment share) are computed for the United States or for the economies not investigated: NOT_FOUND in the relayed text; the report was not read for it. Owner's rule (apply the scale both ways) cannot be checked from here."
$A design --file $F --check timing --state CHECKED --source "$U" \
  --finding "Report published 2026-11-25, the same day as the determinations for 14 of 16 economies (Kimi, GPT). Evidence and decision are co-dated; comments on the two economies still under review are due 2027-01-05 (Kimi). Whether the China evidence was open to comment before the determination: NOT_CHECKED."

$A tool --file $F --id T1 --card 03 --state RUN --source "$U" --error-type E3_DEFAULTED_SLOT \
  --output "Pettis is cited at fns. 112, 129, 135, 136 (Kimi). Four citations to one author's mechanism are one line of evidence, not four. Rhodium Group is cited beside him at fn.135 (GPT). Shared-source structure of the remaining citations: NOT_RUN."

$A decide --file $F --id D1 --state UNRESOLVED \
  --text "Does a claim graded IMPOSED at its counterfactual (C1) justify a proposed duty of about 20% on China? Confidence in C1 is a separate question from whether C1 justifies the action."
$A decide --file $F --id D2 --state UNRESOLVED \
  --text "What do the duties themselves cost in held goods, power, labour and days (hold-ledger rows), and where is that set beside the capacity claim? Not in the relayed text."
$A check --file $F || true
$A report --file $F > $OUT/report.md
