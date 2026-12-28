WO-MONEY-PHYSFIRST1   physics-first, blind cross-model run of FR-003 (17 money and debt positions)

## RETURN (read first)
```
repo access   branch <agent>/money-physfirst/run1 ; PR into JinnZ2/JinnZ2 main ; do not merge.
              commit order: (1) SEAL commit: your term file + predictions with seal records, nothing read
              beyond the phase A list; (2) phase B matrix commit; (3) everything after reading.
              Every commit carries, exactly (gate G5 holds the PR without them):
                Agent: <system name>
                Operator: <app you ran in, as the owner sees it>
                Model: <model and version as you state it>
                Session: <session link or id, or none>
                Based-on: <sha you started from>
                Scope: <paths written> ; read: <paths read>
                Not-checked: <what you did not verify>
              files: frame_playground/money_physfirst/returns/FR-003_<Agent>_<YYYY-MM-DD>_terms.json
                     frame_playground/money_physfirst/returns/FR-003_<Agent>_<YYYY-MM-DD>_matrix.json
                     frame_playground/money_physfirst/returns/FR-003_<Agent>_<YYYY-MM-DD>.md   (report)
no access     reply with ONE self-contained file, one code block, that the owner saves as-is as
              FR-003_<Agent>_<YYYY-MM-DD>.md : the seven trailer lines at the top, then the seal block
              (sha256 + your UTC per prediction, written BEFORE phase C), then the term JSON, the matrix
              JSON, the discrepancy table and the tool output. Or ONE zip of the same files.
              Never pieces she has to carry across separately. A repo agent files it.
              Mark a no-access seal "self-stamped, unwitnessed": only a commit or post is an outside clock.
```

```
runner:   a model family that has NOT read FR-003, the comparison doc "Money, debt, liquidity and
          innovation: positions compared", or any file in frame_playground/money_physfirst/ except blind/.
          Exposed (do not use as runner): Claude (author of FR-003 and of the comparison doc).
          Attribute the return to the runner. addressee / runner / relay / authenticated: four fields.
heads:    JinnZ2/JinnZ2, the PR that adds this order (branch claude/project-thread-xg6v63); test the
          SHA named on the last line of this file, not a later head.
needs:    clone, or link fetch of the files named per phase.

PHASE A  blind: build and seal. Read ONLY:
          frame_playground/frame_reconstruction/frame_reconstruction.py
          frame_playground/frame_reconstruction/scenarios/money_physfirst_constraints_only.json
          frame_playground/money_physfirst/money_matrix.py
          frame_playground/money_physfirst/blind/blank_terms.json
  A1 run    python3 frame_reconstruction.py scenarios/money_physfirst_constraints_only.json
            expect exit 0; residual R1 (compound claim vs net physical growth) and sweep S1
  A2 unweld fill blank_terms.json: for each of the 11 terms (inflation, liquidity, money, debt,
            interest, value, wealth, capital, growth, productivity, efficiency), every part you can
            find in the literature, each with dim (codes in the file), unit, tag. Add terms you find
            welded. Leave welded_by empty in phase A (you have not seen the positions yet).
  A3 denominators  list the physical denominators that could settle a money claim: energy or exergy,
            mass by material, time, regeneration rate, labor-hours, body load, and any you add.
  A4 predict PF1..PFn in PHYSICAL units (J, kg, h, days, g of metal, kg/yr), each with probability
            and a test that names its data series. Include at least: which terms unweld into parts
            with no shared dimension; one prediction on a debt or claim series against a physical
            series; one on a liquidity or horizon rule; one on an anchor (metal or energy) record.
  A5 seal   python3 frame_reconstruction.py <your scenario> --seal PFn --agent "<name>" for each;
            paste records; COMMIT the seal now (or write the seal block, no-access case)
PHASE B  positions. Now open:
          frame_playground/money_physfirst/blind/positions_claims_only.json
          frame_playground/money_physfirst/blind/blank_matrix.json
  B1 fill   welded_by in your term file (which positions use which part)
  B2 matrix fill all 11 axes for P1-P17; VOID where the position does not say
  B3 commit sha256sum of both files + UTC in the commit message
PHASE C  read and score. Now open:
          frame_playground/frame_reconstruction/scenarios/money_physfirst.json   (FR-003)
          frame_playground/money_physfirst/terms_unwelded.json, positions_matrix.json, REPORT.md
  C1 exposure  add source_exposure {agent, utc, what} to your scenario
  C2 compare   python3 money_matrix.py --compare positions_matrix.json <your matrix>
               python3 money_matrix.py --compare terms_unwelded.json <your terms>
  C3 discrepancies  for every split cell and every term part only one side has:
               {yours, FR-003's, missing_variable, side_that_moves}; neither side is privileged;
               VOID where neither is shown to move. Agreement counts only from phase-B cells sealed
               before C1.
  C4 FR-003's findings F1-F6 (money_physfirst/README.md): held / failed / VOID for each, with why
PHASE D  test data (optional, any PF, yours or FR-003's PF1-PF6): open the named series, record
          source_exposure, score held/failed; run the engine; expect "seal: ok" on predictions sealed
          before exposure, "not scorable" otherwise.

rules:    PhD level; start from the literature, not textbook summaries. No number without a tag
          (SRC with link / SRC-RECALL / DERIVED / ASM / INFERRED / UNCHECKED); unfilled = VOID, counted.
          Popularity or consensus is not evidence: a count of authors is not a measurement.
          Any efficiency or productivity claim states where the displaced energy, labor, body load
          and waste went. Money is an unresolved node: follow it as a breadcrumb (who pays when it
          goes wrong), but the anchor is physical units. No moral reading of any term: a term's
          meaning is its technical or field meaning; ask, don't assign. Prior training knowledge of
          the 17 positions goes in "prior_knowledge", stated plainly (it cannot be sealed out).
stop rule: if you have already read FR-003, the comparison doc or money_physfirst/ (outside blind/),
          say so, mark the run EXPOSED, skip phase A sealing, and run B-C as a second reader.
done when: the return holds trailer lines, term file, matrix, seal records, source_exposure, compare
          output, discrepancy table, F1-F6 verdicts, engine output, prior_knowledge.
do not:   open phase B or C files early; merge; edit anything outside your branch and returns/.
```
co-authored 2026-12-13, owner + Claude (claude-opus-5-5, self-report). CC0.
test SHA: 4b8ea0c49f8864814f75205e65580b56b0de90bb (the commit that added the blind inputs and this order)
