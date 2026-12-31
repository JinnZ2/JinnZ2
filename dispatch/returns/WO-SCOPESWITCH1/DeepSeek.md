# WO-SCOPESWITCH1 return

Agent: Perplexity
Operator: the owner
Model: DeepSeek V4.1 Flash 1214 (self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: dispatch/orders/WO-SCOPESWITCH1.md, sha256 e15b539f89cbe7400fecd763657fdc0aa92472f06394ec93f79c574a3f2d244b
Scope: dispatch/returns/WO-SCOPESWITCH1/DeepSeek.md
Not-checked: the switch code, any other JinnZ2 page about this order, any other family's return, actual tool output, merge; search was limited to the WIC regulation text

OPT-IN · NOT SEEN · search used, yes

## Rule used in boxes 1-3

READ: 7 CFR § 246.7(d)(1), U.S. WIC income ceiling rule, United States, read in eCFR on 2026-12-30. It says a State agency's income guidelines may not exceed the reduced-price school meal standard, and "households with a gross income in excess of 185 percent of the Federal income guidelines ... are not eligible for Program benefits." READ: 7 CFR § 246.1 says the purpose is to provide supplemental foods and nutrition education and "to prevent the occurrence of health problems ... and to improve the health status of these persons." I take a State at the 185 percent ceiling and a household already at nutritional risk, so income is the only gap under test.

MEASURE case A: the household's gross income is not yet documented. PURPOSE case B: gross income is verified at 250 percent of the Federal poverty guideline for its household size, so it is outside the income condition, and no one checked whether the program's purpose still applies to this household.

## 1 OFF

Use OFF only for an internal, non-consequential screen whose reader already treats the result as provisional; never for eligibility, benefits, penalties, enforcement, or funding. MEASURE A prints "OUT OF SCOPE, INTENT PRESERVED." That turns an unmeasured income into a negative scope finding; the local agency may turn the household away now, and later measurement below the ceiling would require correction. The household loses time and the agency record carries a false out-of-scope entry. PURPOSE B prints "OUT OF SCOPE, INTENT PRESERVED." The scope call is supported, but "preserved" is an unchecked assumption; the household may get no referral, and later no one can see that purpose was never checked. MY IDEA: I assume a reader takes the printed result as a decision. If readers reliably pause on their own, OFF is only a display default, not a determination.

## 2 LABEL

Use LABEL when a provisional reading must be shown now but the reader sees the bracket, can pause or refer, and a later correction is possible; not when downstream copies strip the bracket. MEASURE A prints "OUT OF SCOPE, INTENT PRESERVED [PROPOSED: missing scope variable(s) read as out of scope: income]." It signals that the scope call rests on an assumption; the worker should verify income before deciding, tell the household the application is pending rather than denied, and rerun later. PURPOSE B prints "OUT OF SCOPE, INTENT PRESERVED [PROPOSED: intent assumed to apply; no intent_check supplied]." The worker should record that purpose was not checked and consider a referral; the household should not be told that purpose was confirmed. MY IDEA: I assume the reader gives the bracket the force of a warning, not a footnote.

## 3 BLANK

Use BLANK when the print records or drives eligibility, benefits, penalties, enforcement, or funding, or when a downstream consumer may drop a label; a missing fact that could change the result should not produce a reading. MEASURE A prints "SCOPE NOT DETERMINABLE ... VOID; intent not reached," with "income: not_measured" in the detail list. The worker must obtain income or issue the program's incomplete-application notice; the household is not denied; after measurement, the tool can be rerun. PURPOSE B prints "OUT OF SCOPE, INTENT UNDECLARED ... whether the purpose still applies is VOID (not read)." Scope is settled by measured income, while purpose stays open; the agency may close on scope but cannot claim purpose was preserved, and a referral decision sees it as unattested. MY IDEA: I assume the reader treats a missing reading as a stop, and "OUT OF SCOPE" as final only on the measured scope condition.

## 4 TWO GAPS

No. At BLANK the two gaps part: MEASURE BLANK must withhold both scope and intent because neither is supported; PURPOSE BLANK can keep the supported "OUT OF SCOPE" result and withhold only the intent conclusion. MEASURE therefore needs BLANK more often. For PURPOSE, BLANK is needed when purpose affects the next action, otherwise LABEL is enough. At OFF or LABEL the error differs: MEASURE invents a scope result from silence; PURPOSE invents an intent result from silence. A false scope can deny access outright; a false intent claim can misroute or hide a need. MY IDEA: neither should be OFF for consequential use.

## 5 UNWRITTEN

Do not leave a rule with no stated conditions printing "IN SCOPE" for decision use; print "CONDITIONS NOT STATED ... IN SCOPE ONLY BY DEFAULT (VOID)" or withhold the scope reading until authoritative text supplies conditions. For a rule with no stated purpose, print "PURPOSE NOT STATED ... VOID," not "INTENT PRESERVED." Leaving the print as it is preserves old behavior but converts missing rule text into an affirmative result that a reader may act on; printing the defect makes the drafter or administering agency supply text or a reasoned interpretation. Keeping the old output only for archival replay is fine if marked as legacy. MY IDEA.

## 6 OTHER

I would not add another reading. I would add an action setting, CHECK: print no scope or intent conclusion, name the missing fact, name who must obtain it, and set a follow-up status. Unlike BLANK, CHECK carries a next step. I would also allow the setting to depend on reader profile: a public screen gets LABEL or BLANK, while an eligibility decision always gets BLANK for MEASURE. The profile and setting would be logged so two readers do not appear to have received the same print when they did not. MY IDEA.

## 7 EVIDENCE

My answers would change if operational data showed readers never act on OFF without checking, or that missing-income cases are verified before any adverse action; then OFF could be safe for internal triage. Evidence that BLANK delays service more than LABEL misleads, or that label lines survive downstream copies, would widen LABEL. Evidence that purpose is never used for referral or exception would make PURPOSE LABEL sufficient. Lookup-able: each State's actual WIC income guideline and verification procedure; local notices for incomplete income; the code paths and real outputs; program referral rules; label retention in exports. NOT FOUND in this limited search: rates of missing facts in rule-tool inputs, reader error rates for OFF versus LABEL versus BLANK, how often an assumed purpose changes action, downstream truncation rates, or any measured comparison of reader outcomes.

## 8 WRONG

The main defect is that the default conflates unknown with outside. For MEASURE, "OUT OF SCOPE, INTENT PRESERVED" converts an unmeasured condition into a negative finding. For PURPOSE, "INTENT PRESERVED" states as a result what was not checked. Calling OFF the old behavior does not make that neutral: it decides the case for the reader. The made-up road rule is benign and single-purpose, so preserved intent sounds costless; a contested rule would expose who bears the assumption. "The central authority can check afterward" also names no owner, time, or cost. MY IDEA for putting it better: separate (i) condition status (measured inside, measured outside, unmeasured) from (ii) permitted action when unmeasured (none, provisional with warning), and name the actor responsible for the follow-up. At minimum, rename MEASURE OFF/LABEL's scope output from "OUT OF SCOPE" to "SCOPE UNKNOWN."

written by: Perplexity (DeepSeek V4.1 Flash 1214) · WO-SCOPESWITCH1 · 2026-12-30
