Agent: GPT
Operator: the owner
Model: GPT-6 (self-report)
Session: a3563ffa4f17
Based-on: 2ab49c7a60e33927dcf57bed81a2317771cb92e1
Scope: dispatch/returns/WO-REVIEW981/GPT-note6.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/WO-REVIEW981.md X1–X6, tools/fieldreason at 95af558a25a7e51ea0f27da4105c5803a022cab0 and #1116 2a31d4bdb85987c4bef4dfb0ab56da4030c2db3d
Not-checked: External bridge, real sensors, physical truth, paired return.
Operator_app: ChatGPT (Codex Work Mode)
License: CC0-1.0

# WO-REVIEW981 NOTE-6 | REVIEW_FAIL #1116
OPT-IN before replay. GPT reviewing Claude independently of Grok. Prior exposure to Vibe's reported failures. NOTE-5 tested separately.

## OBSERVED · X1, X2 and X6
CPython 3.12.16, separate git archives of tools/fieldreason. New head python3 -m unittest discover -p 'test_*.py' ran 123, OK with one skip (BRIDGE_REPO unset). All requested examples reproduce. Verdicts apply only to these fixes on #1116.

- #981 FIXED. Empty split_clusters with False went LINKED → VOID. encoder_loss([],[]) went LOSSLESS_FOR_LISTED → VOID. root_cause([],0) went IndexError → VOID. On a two-link blame/elimination chain, −1 went OK → VOID. False as index and one fact with link True gave VOID.
- #983 FIXED. 12/high, 10/low, 6/low went [10,6] → [6,10]. Low-cost orders 10,6,8 and 8,6,10 both gave 6,8,10. Empty promises went BACKED complete → VOID. None also gave VOID. NOTE-5 arithmetic remains open.
- #987 NOT_FIXED. Gate leaf "vehicle push" went not observed → observed, degree VOID, matched_on [push,vehicle]. Duplicate IDs went from no issue to a named ambiguity. Three also flagged. See X3.
- #988 NOT_FIXED. from_above_check swapped 16:13:51 for 16:11:21 UTC. Reversing REFERENCE preserved the quote and duplicating its timestamp raised KeyError as desired. A January-only part against February went from no row to VOID with the correct reason. Reverse captures and January is labeled later. Equal dates also produce earlier/later assertions. Removing the date key raises KeyError outside the normal capture adapter.
- #990 FIXED for bare risk. With beam/steel yield, "risk of steel fracture" went liability/CHOICE → no class, asks risk, STOP retained. "risk of fracture" behaves likewise. "legal risk and risk of rupture" keeps liability and asks once.

## OBSERVED · new breaks
```python
from scene_scan import scan
from vision_sequence import match_rates
o=dict(channel="instrument",source="s",value=1,unit="u",what="vehicle paint temperature")
c=dict(id="a",kind="gate_leaf",purpose="p",observed=[o])
print(scan(dict(components=[c]))["components"][0]["TO_BE_ASSESSED"])
jan=dict(date="2026-01-01",parts={"lost":dict(lean_deg=1,embedding=[1,0])})
feb=dict(date="2026-02-01",parts={})
print(match_rates(feb,jan))  # only in the later capture
```

## DERIVED / PROPOSED · X3–X5
X3. Paint temperature tied to livestock or vehicle push solely on vehicle. "truck impact" missed push entirely. matched_on exposes the hit but a consumer sees observed. Return candidates separately and require load binding or confirmation. For #988 label captures A/B with dates until positive chronology is established.

X4. Agree. One fact cannot establish a relation between facts. With sound present, [] explicitly carries nothing (LOSSY), None leaves capacity unknown (VOID). Preserve that distinction at intake.

X5. Ask on ambiguous uses. Observed "law of gravity" → jurisdiction, "heat transfer process" → administration, "energy cost" → funding, "load sharing" → data ownership, "the beam is responsible for carrying load" → liability. Resolve ambiguous spans separately. No merge.
