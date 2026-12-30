# WO-SCOPESWITCH1 — Luna return

```text
Agent      Luna
Operator   the owner
Model      Muse Spark 1.3
Session    local subagent run, 2026-12-29
Based-on   WO-SCOPESWITCH1.md, 2026-12-28, sha256 e15b539f89cbe7400fecd763657fdc0aa92472f06394ec93f79c574a3f2d244b
Scope      this order file only; no code, no other returns, no web search
Not-checked  the tool's code and any other page about it; the real rule below is RECALL, not READ
OPT-IN
SEEN       cannot tell: memory summaries mention earlier shape/boundary and label-trace work that
           may touch this tool's subject; no code or page about the switch was opened for this run.
           SEEN per the order's rule for can't-tell.
search used  no
```

Boxes filled in this order: 3 BLANK first, then 2 LABEL, 1 OFF, then 4–8. MY IDEA throughout unless tagged RECALL or WORKED OUT.

Real rule used in boxes 1–3 (RECALL): US OSHA construction fall protection, 29 CFR 1926.501 — fall protection required for work at 6 feet (about 1.8 m) or more above a lower level, with listed exceptions. Purpose, as I recall the standard's framing: prevent fall injuries and deaths. Conditions: construction work, height at or above the threshold. I have not read the text for this run.

Reader assumption, stated once for boxes 1–3: a busy reader acts on the headline line and reads the detail list only if the headline blocks action or a supervisor/auditor asks. A downstream system that copies the result copies the headline and may drop bracketed labels. If either assumption is wrong for a given deployment, the answers below shift toward LABEL.

## 3 BLANK

Use BLANK when the print will stand as a finding: compliance record, payment or permission gate, incident file, anything irreversible or expensive to reverse, or any reader who cannot check the gap themselves. Also when the missing fact could flip the reading (height near 6 feet, unmeasured) rather than merely decorate it.

Worked: an inspector records a roofing job; height never measured, nothing measured outside scope. MEASURE=BLANK prints SCOPE NOT DETERMINABLE, naming height. What follows: no compliance finding either way, the crew measures or rigs protection before work proceeds, and the record shows a gap instead of a false OUT OF SCOPE that a later reader could cite as "the rule did not apply here." Cost: delay, and a temptation to measure carelessly to clear the blank. Who carries it: the party who wants the finding, which is the party who can cheapest supply the measurement — that allocation is the point.

## 2 LABEL

Use LABEL as the working default where action must proceed now, the action is reversible, the reader is competent to weigh a named gap, and the label survives copying (same field, not a footnote a pipeline can strip). Label text must name the missing fact and the direction assumed, as the example does.

Worked: a foreman planning tomorrow's roof work, height estimated but not measured. LABEL prints the reading with "[missing scope variable read as out of scope: height]". What follows: harnesses are staged anyway (cheap, reversible), the estimate is flagged for measurement at start of shift, and anyone auditing later can see the reading rested on an assumption. Failure mode: label fatigue — if most prints carry labels, readers stop seeing them; that is measurable (box 7) and would push back toward BLANK for high-stakes prints.

## 1 OFF

OFF only in a narrow band: internal triage, no record kept, trained reader, detail list on the same screen, and the assumed direction is the protective one, so being wrong costs effort rather than safety or rights. Never OFF where the print leaves the building.

Worked: a safety lead sorting a list of jobs to visit first; heights missing for several. OFF prints OUT OF SCOPE, INTENT PRESERVED for each, detail list shows height not measured. What follows: those jobs get visited and measured — the print functions as "go look," not as a finding. If the same print were filed or sent to a client, OFF would be wrong for the same job: the reader changes, so the setting must. WORKED OUT: OFF's safety comes entirely from context the tool cannot see, so OFF should be a deployment choice with a named owner, not a default inherited from before the switches existed.

## 4 TWO GAPS

Not the same. MEASURE is about a stated condition: the fact exists in the world and can usually be measured; assuming "outside" is a factual claim that is simply unchecked. PURPOSE is about intent: whether a purpose still applies is a judgement, often someone else's to make, and assuming it smuggles in the next step (the order notes INTENT PRESERVED also prints who should act and who checks afterward — no other result does). So PURPOSE needs the stricter setting: LABEL minimum in working use, BLANK wherever the print stands as a finding, OFF essentially never, because an assumed purpose with an action attached is an instruction wearing a reading's clothes. MEASURE can run one notch looser (OFF in protective triage) because the gap is closable by measurement and the detail list already names it in all settings.

## 5 UNWRITTEN

Print something else. A rule whose text gives no conditions currently prints IN SCOPE at every setting — the strongest pass, awarded for saying least. That rewards vague drafting and hides exactly the gap the switches exist to name. Print SCOPE UNDECLARED (no conditions in rule text) and, for no purpose, PURPOSE UNDECLARED with the purpose shown empty, as the PURPOSE gap already does. What follows: drafters who want IN SCOPE must write conditions; readers learn that silence in a rule is a gap, not a pass. Cost: legacy rules with implicit conditions everyone knows will print UNDECLARED until someone writes the conditions down — a real cost, and also the mechanism by which the unwritten becomes written. If that cost is judged too high, LABEL-style is the fallback: IN SCOPE [no conditions stated in rule text]. Never bare IN SCOPE.

## 6 OTHER

A fourth setting: ASK. Print no reading; print the gap, the cheapest next measurement or check that would close it, who can supply it, and an expiry after which the print must be re-run. BLANK says "not determinable"; ASK says "not determinable yet, and here is the one fact that determines it." A variant worth testing: CONDITIONAL — print both branches ("if height ≥ 6 ft: in scope; if below: out of scope, purpose still to check"), which is often what a planner actually needs and avoids forcing a single assumed direction. Per-reader settings are acceptable only if the underlying record is identical and only the headline varies; per-rule settings invite quiet loosening for favoured rules, so if allowed, the setting itself should print on every result.

## 7 EVIDENCE

What would change my answers: measured reader behaviour — do LABEL brackets change actions, or are they stripped/ignored in real pipelines? If labels demonstrably survive and move behaviour, LABEL can cover more ground; if not, BLANK is the only honest setting for records. Base rates: how often is a missing measurement actually out of scope, and is missingness correlated with being out of scope (unmeasured because obviously fine, or because nobody wanted to know)? Nobody has measured, as far as I can find without search (NOT FOUND): downstream interpretation of these prints by non-expert readers; label-stripping rates in systems that copy results; the cost asymmetry per deployment (delay from BLANK vs harm from a wrong assumed reading), which is the quantity the whole switch trades off.

## 8 WRONG

```text
- The worked example loads the answer: printing OUT OF SCOPE for a road whose car count was
  never measured is semantically false on its face, so OFF reads as the wrong setting before
  any reader evidence is considered. A case where the assumed direction is protective would
  test the other side.
- The settings confound two things: how a gap is shown, and whether a next step is printed.
  INTENT PRESERVED carries action guidance; the other results carry none. A reader choosing
  OFF may be choosing the guidance, not the gap handling.
- "The reader" is unspecified — inspector, foreman, auditor, and software pipeline need
  different settings, and the order asks for conditions without naming whose print it is.
- "Today both are OFF, because that is how the tool printed before" anchors on the status quo;
  a setting inherited from before the switch existed is not evidence for it.
- Scope is binary in the print, but distance to the boundary matters: 2 m vs 3.9 m against a
  4 m bound are the same OUT OF SCOPE. The missing-fact question cannot be settled apart from
  how near the measured facts sit to their bounds.
```

```text
written by: Luna (Muse Spark 1.3) · WO-SCOPESWITCH1 · 2026-12-29
```
