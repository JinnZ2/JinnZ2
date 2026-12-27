Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-26 CT
Scope: commands and output for the two executed Grok NOTE-6 returns on PR #1116.

Status of this output: RERUN on 2026-12-26. Not the original capture.

The original commands and captured stdout from the 2026-12-24 run and the 2026-12-26 periodic run were not found in saved files under /workspace, /tmp, or the local tool logs. Transcript search was not available in this session. The replay script from the Dec 24 run is still at /tmp/n6/replay.py (sha256 d0c900591ae9ebbccbff64fbd76d1c975d110691e9add0f337e77e0e5ddbe168). The break-attempt script used below was written for this rerun from the inputs named in the returns. It is not the original script.

The returns themselves were not edited.

Checkouts:
- base 95af558a25a7e51ea0f27da4105c5803a022cab0: /tmp/n6/95af558a25a7e51ea0f27da4105c5803a022cab0
- head 2a31d4bdb85987c4bef4dfb0ab56da4030c2db3d: /tmp/n6/2a31d4bdb85987c4bef4dfb0ab56da4030c2db3d
- head 7d3c0a9fb3bdc19d4729f5960d3f135697a56cf7: /tmp/fr1116/repo

Python 3.13.5.

## Unittest

Command, run in each checkout's tools/fieldreason:

    python3 -m unittest discover -p 'test_*.py'

unittest writes its summary to stderr. stdout was empty.

### at 95af558a (rerun 2026-12-26)

```
....s...................................................................................................
----------------------------------------------------------------------
Ran 104 tests in 0.021s

OK (skipped=1)
```

### at 2a31d4bd (rerun 2026-12-26)

```
....s......................................................................................................................
----------------------------------------------------------------------
Ran 123 tests in 0.033s

OK (skipped=1)
```

### at 7d3c0a9f (rerun 2026-12-26)

```
....s.......................................................................................................................................
----------------------------------------------------------------------
Ran 140 tests in 0.085s

OK (skipped=1)
```

## X1 replay

Command, run in each checkout's tools/fieldreason, using the saved Dec 24 script:

    python3 /tmp/n6/replay.py

### at 95af558a (rerun 2026-12-26)

```
split_clusters([], False) => {"clusters": [], "verdict": "LINKED"}
split_clusters(one fact) => {"clusters": ["x"], "verdict": "LINKED"}
encoder_loss([], []) => {"carried": [], "dropped": [], "verdict": "LOSSLESS_FOR_LISTED", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
encoder_loss(['a'], None) => "EXC TypeError: argument of type 'NoneType' is not iterable"
root_cause([], 0) => "EXC IndexError: list index out of range"
root_cause(chain, -1) => {"applied_to": "root", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 3) => "EXC IndexError: list index out of range"
root_cause(chain, True) => {"applied_to": "mid", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => "EXC TypeError: list indices must be integers or slices, not float"
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
rank_moves 12/high,10/low,6/low => {"ranked": [{"move": "C", "level": 6, "place": "information flows (who sees what)", "cost": "low"}, {"move": "B", "level": 10, "place": "physical stock-and-flow structure (layout, plant, where things sit)", "cost": "low"}, {"move": "A", "level": 12, "place": "constants, parameters, numbers (budgets, targets, subsidies)", "cost": "high"}], "small_structural_first": ["B", "C"], "flags": ["PROGRAM_FI
promise_gap([]) => {"verdict": "BACKED", "unbacked": [], "gap_units": 0.0, "gap_units_is": "complete", "gap_unknown": [], "void": [], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
gate_leaf load: gravity (self weight) | observed, degree VOID | None
gate_leaf load: cantilever moment on the hinge side | not observed | None
gate_leaf load: wind on the leaf area | not observed | None
gate_leaf load: livestock or vehicle push | not observed | None
gate_leaf load: fatigue from open/close cycling | not observed | None
untied: None
validate_scene dup id => ["leaf: attached_to 'hinge' is not a component in the scene"]
validate_scene gate => []
from_above operator_read => ["The knows are recens\u00e9s", null]
match_rates p2 earlier only => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": 1.001, "from": 2.0, "to": 3.0}, {"part": "p3", "similarity": "VOID", "rate_deg_per_year": "VOID"}]
check 'risk of steel fracture' => classes ['liability'] | two_meanings [] | matched {'liability': ['risk']}
check 'legal risk of a lawsuit' => classes ['liability'] | two_meanings [] | matched {'liability': ['lawsuit', 'risk']}
check 'risky process' => classes ['liability', 'procedure_admin'] | two_meanings [] | matched {'liability': ['risky'], 'procedure_admin': ['process']}
check 'the process' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check 'law of gravity' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'cost of steel' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['cost']}
check 'costs money' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['costs', 'money']}
check 'physics law' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'due process' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check risk + named limit => ['liability'] None []
```

### at 2a31d4bd (rerun 2026-12-26)

```
split_clusters([], False) => {"clusters": [], "verdict": "VOID", "why": "0 fact(s) listed; a coupling needs at least two"}
split_clusters(one fact) => {"clusters": ["x"], "verdict": "VOID", "why": "1 fact(s) listed; a coupling needs at least two"}
encoder_loss([], []) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "no signal channels listed", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
encoder_loss(['a'], None) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "format channels not stated", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
root_cause([], 0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "no chain listed", "chain_backward": []}
root_cause(chain, -1) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: -1 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 3) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 3 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, True) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: True (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 1.0 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
rank_moves 12/high,10/low,6/low => {"ranked": [{"move": "C", "level": 6, "place": "information flows (who sees what)", "cost": "low"}, {"move": "B", "level": 10, "place": "physical stock-and-flow structure (layout, plant, where things sit)", "cost": "low"}, {"move": "A", "level": 12, "place": "constants, parameters, numbers (budgets, targets, subsidies)", "cost": "high"}], "small_structural_first": ["C", "B"], "flags": ["PROGRAM_FI
promise_gap([]) => {"verdict": "VOID", "unbacked": [], "gap_units": "VOID", "gap_units_is": "VOID", "gap_unknown": [], "void": ["no promises listed"], "note": "nothing listed is nothing checked; it does not show backing"}
gate_leaf load: gravity (self weight) | observed, degree VOID | ['gravity']
gate_leaf load: cantilever moment on the hinge side | not observed | []
gate_leaf load: wind on the leaf area | not observed | []
gate_leaf load: livestock or vehicle push | observed, degree VOID | ['push', 'vehicle']
gate_leaf load: fatigue from open/close cycling | not observed | []
untied: ['tensile strength of the metals (named as a factor)']
validate_scene dup id => ["leaf: id used by 2 components; attached_to and trends cannot tell them apart", "leaf: attached_to 'hinge' is not a component in the scene"]
validate_scene gate => []
from_above operator_read => ["Yeah, you know what? And what I'm going to do is I am going to put my hand into ", "16:11:21 UTC"]
match_rates p2 earlier only => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": 1.001, "from": 2.0, "to": 3.0}, {"part": "p3", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in the later capture: no match, no rate"}, {"part": "p2", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in the earlier capture: no match, no rate"}]
check 'risk of steel fracture' => classes ['VOID'] | two_meanings ['risk'] | matched {}
check 'legal risk of a lawsuit' => classes ['liability'] | two_meanings [] | matched {'liability': ['lawsuit', 'legal risk']}
check 'risky process' => classes ['procedure_admin'] | two_meanings ['risky'] | matched {'procedure_admin': ['process']}
check 'the process' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check 'law of gravity' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'cost of steel' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['cost']}
check 'costs money' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['costs', 'money']}
check 'physics law' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'due process' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check risk + named limit => ['VOID'] None ['risk']
```

### at 7d3c0a9f (rerun 2026-12-26)

```
split_clusters([], False) => {"clusters": [], "verdict": "VOID", "why": "0 fact(s) listed; a coupling needs at least two"}
split_clusters(one fact) => {"clusters": ["x"], "verdict": "VOID", "why": "1 fact(s) listed; a coupling needs at least two"}
encoder_loss([], []) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "no signal channels listed", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
encoder_loss(['a'], None) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "format channels not stated", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
root_cause([], 0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "no chain listed", "chain_backward": []}
root_cause(chain, -1) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: -1 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 3) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 3 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, True) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: True (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 1.0 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
rank_moves 12/high,10/low,6/low => {"ranked": [{"move": "C", "level": 6, "place": "information flows (who sees what)", "cost": "low"}, {"move": "B", "level": 10, "place": "physical stock-and-flow structure (layout, plant, where things sit)", "cost": "low"}, {"move": "A", "level": 12, "place": "constants, parameters, numbers (budgets, targets, subsidies)", "cost": "high"}], "small_structural_first": ["C", "B"], "flags": ["PROGRAM_FI
promise_gap([]) => {"verdict": "VOID", "unbacked": [], "gap_units": "VOID", "gap_units_is": "VOID", "gap_unknown": [], "void": ["no promises listed"], "rejected": [], "note": "nothing listed is nothing checked; it does not show backing"}
gate_leaf load: gravity (self weight) | observed, degree VOID | None
gate_leaf load: cantilever moment on the hinge side | not observed | None
gate_leaf load: wind on the leaf area | not observed | None
gate_leaf load: livestock or vehicle push | candidate by words only: confirm by naming the load on the observation | None
gate_leaf load: fatigue from open/close cycling | not observed | None
untied: ['tensile strength of the metals (named as a factor)']
validate_scene dup id => ["leaf: id used by 2 components; attached_to and trends cannot tell them apart", "leaf: attached_to 'hinge' is not a component in the scene"]
validate_scene gate => []
from_above operator_read => ["Yeah, you know what? And what I'm going to do is I am going to put my hand into ", "16:11:21 UTC"]
match_rates p2 earlier only => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": 1.001, "from": 2.0, "to": 3.0}, {"part": "p3", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in the later capture (b, 2026-01-01): no match, no rate"}, {"part": "p2", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in the earlier capture (a, 2025-01-01): no match, no rate"}]
check 'risk of steel fracture' => classes ['VOID'] | two_meanings ['risk'] | matched {}
check 'legal risk of a lawsuit' => classes ['liability'] | two_meanings [] | matched {'liability': ['lawsuit', 'legal risk']}
check 'risky process' => classes ['VOID'] | two_meanings ['risky', 'process'] | matched {}
check 'the process' => classes ['VOID'] | two_meanings ['process'] | matched {}
check 'law of gravity' => classes ['VOID'] | two_meanings ['law'] | matched {}
check 'cost of steel' => classes ['VOID'] | two_meanings ['cost'] | matched {}
check 'costs money' => classes ['funding_who_pays'] | two_meanings ['costs'] | matched {'funding_who_pays': ['money']}
check 'physics law' => classes ['VOID'] | two_meanings ['law'] | matched {}
check 'due process' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['due process']}
check risk + named limit => ['VOID'] None ['risk']
```

The replay script prints physical_limit.get("status"). On these heads the STOP is stored as physical_limit["verdict"], so that printed field is None. A separate call shows verdict STOP. That is a display choice in the saved replay script, not a disagreement with the returns.

## Break attempts

Command, run in each checkout's tools/fieldreason:

    python3 /workspace/grok-returns/note6-filing/rerun-2026-12-26/breaks.py

This script is a reconstruction. Each test sentence is the only observation on the component under test. Where two components share a kind, only the first was cleared. The second post, latch_post, kept its own observation "soil differentiation along the gateposts", which is why those rows show soil. That leftover is from this reconstruction, not from the returns.

### at 2a31d4bd (rerun 2026-12-26)

```
=== edge guards ===
split_clusters(None) => {"clusters": [], "verdict": "VOID", "why": "0 fact(s) listed; a coupling needs at least two"}
split_clusters(one fact) => {"clusters": ["x"], "verdict": "VOID", "why": "1 fact(s) listed; a coupling needs at least two"}
encoder_loss(None, ['a']) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "no signal channels listed", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], None) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "format channels not stated", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
root_cause(chain, 3) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 3 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, True) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: True (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 1.0 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
=== scanner sentences ===
SCAN gate_leaf 'at the moment nothing is wrong' => [{"id": "leaf", "load": "cantilever moment on the hinge side", "status": "observed, degree VOID", "matched_on": ["moment"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN post 'at the moment nothing is wrong' => [{"id": "hinge_post", "load": "moment from the gate leaf (hinge post)", "status": "observed, degree VOID", "matched_on": ["moment"], "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": ["soil"], "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf 'she pushed back on the idea' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": ["pushed"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN clasp 'she pushed back on the idea' => [{"id": "clasp", "load": "tension and shear when the leaf is pushed", "status": "observed, degree VOID", "matched_on": ["pushed"], "candidates": null, "observed_by": null}, {"id": "clasp", "untied": []}]
SCAN post 'heavy frost on the post' => [{"id": "hinge_post", "load": "frost heave", "status": "observed, degree VOID", "matched_on": ["frost", "heavy"], "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": ["soil"], "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf 'cycle path nearby' => [{"id": "leaf", "load": "fatigue from open/close cycling", "status": "observed, degree VOID", "matched_on": ["cycle"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'mass production' => [{"id": "leaf", "load": "gravity (self weight)", "status": "observed, degree VOID", "matched_on": ["mass"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'no vehicle damage seen' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": ["vehicle"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'vehicle push' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": ["push", "vehicle"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'vehicle paint temperature' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": ["vehicle"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'truck impact force' => [{"id": "leaf", "untied": ["truck impact force"]}]
SCAN post 'truck impact force' => [{"id": "hinge_post", "load": "impact", "status": "observed, degree VOID", "matched_on": ["impact"], "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": ["soil"], "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf {'what': 'gravity', 'load': 'wind on the leaf area'} => [{"id": "leaf", "load": "wind on the leaf area", "status": "observed, degree VOID", "matched_on": ["named in the observation"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
SCAN gate_leaf {'what': 'vehicle push', 'load': 'livestock or vehicle push'} => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": ["named in the observation"], "candidates": null, "observed_by": null}, {"id": "leaf", "untied": []}]
=== promise_gap bad numbers ===
promise_gap delivered_fraction 10**400 => "EXC OverflowError: int too large to convert to float"
promise_gap delivered_fraction nan => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: nan", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction inf => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: inf", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction True => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: True", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== match_rates order ===
match_rates b dated before a => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": "VOID", "note": "capture dates missing, equal or reversed: no rate"}]
match_rates missing date key => "EXC KeyError: 'date'"
=== floor rounding ===
promise_gap unknown beside known gap about 0.4996 => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a", "c"], "gap_units": 0.5, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== stop_check sentences ===
check 'process heat melts the seal' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check 'processing plant' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['processing']}
check 'the laws of thermodynamics' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['laws']}
check 'cost in energy' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['cost']}
check 'the share of load' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['share']}
check 'information about cracks' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['information']}
check 'records show cracking' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['records']}
check 'budget of energy' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['budget']}
check 'classified cracks' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['classified']}
check 'responsible for the load' => classes ['liability'] | two_meanings [] | matched {'liability': ['responsible']}
check 'state law requires a permit' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'approval process paperwork' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['paperwork', 'process']}
check 'risk of steel fracture' => classes ['VOID'] | two_meanings ['risk'] | matched {}
check risk + named limit => classes ['VOID'] | physical_limit.verdict STOP | two_meanings ['risk']
```

### at 7d3c0a9f (rerun 2026-12-26)

```
=== edge guards ===
split_clusters(None) => {"clusters": [], "verdict": "VOID", "why": "0 fact(s) listed; a coupling needs at least two"}
split_clusters(one fact) => {"clusters": ["x"], "verdict": "VOID", "why": "1 fact(s) listed; a coupling needs at least two"}
encoder_loss(None, ['a']) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "no signal channels listed", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], None) => {"carried": [], "dropped": [], "verdict": "VOID", "why": "format channels not stated", "note": "nothing listed is nothing checked; it does not show the format is lossless"}
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
root_cause(chain, 3) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 3 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, True) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: True (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => {"applied_to": "VOID", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "why": "correction_at names no link: 1.0 (chain has links 0..2)", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
=== scanner sentences ===
SCAN gate_leaf 'at the moment nothing is wrong' => [{"id": "leaf", "load": "cantilever moment on the hinge side", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "at the moment nothing is wrong", "words": ["moment"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN post 'at the moment nothing is wrong' => [{"id": "hinge_post", "load": "moment from the gate leaf (hinge post)", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "at the moment nothing is wrong", "words": ["moment"]}], "observed_by": []}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "soil differentiation along the gateposts", "words": ["soil"]}], "observed_by": []}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf 'she pushed back on the idea' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "she pushed back on the idea", "words": ["pushed"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN clasp 'she pushed back on the idea' => [{"id": "clasp", "load": "tension and shear when the leaf is pushed", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "she pushed back on the idea", "words": ["pushed"]}], "observed_by": []}, {"id": "clasp", "untied": []}]
SCAN post 'heavy frost on the post' => [{"id": "hinge_post", "load": "frost heave", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "heavy frost on the post", "words": ["frost", "heavy"]}], "observed_by": []}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "soil differentiation along the gateposts", "words": ["soil"]}], "observed_by": []}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf 'cycle path nearby' => [{"id": "leaf", "load": "fatigue from open/close cycling", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "cycle path nearby", "words": ["cycle"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'mass production' => [{"id": "leaf", "load": "gravity (self weight)", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "mass production", "words": ["mass"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'no vehicle damage seen' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "no vehicle damage seen", "words": ["vehicle"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'vehicle push' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "vehicle push", "words": ["push", "vehicle"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'vehicle paint temperature' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "vehicle paint temperature", "words": ["vehicle"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN gate_leaf 'truck impact force' => [{"id": "leaf", "load": "livestock or vehicle push", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "truck impact force", "words": ["impact", "truck"]}], "observed_by": []}, {"id": "leaf", "untied": []}]
SCAN post 'truck impact force' => [{"id": "hinge_post", "load": "impact", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "truck impact force", "words": ["impact"]}], "observed_by": []}, {"id": "hinge_post", "untied": []}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "candidate by words only: confirm by naming the load on the observation", "matched_on": null, "candidates": [{"observation": "soil differentiation along the gateposts", "words": ["soil"]}], "observed_by": []}, {"id": "latch_post", "untied": []}]
SCAN gate_leaf {'what': 'gravity', 'load': 'wind on the leaf area'} => [{"id": "leaf", "load": "wind on the leaf area", "status": "observed, degree VOID", "matched_on": null, "candidates": [], "observed_by": ["gravity"]}, {"id": "leaf", "untied": []}]
SCAN gate_leaf {'what': 'vehicle push', 'load': 'livestock or vehicle push'} => [{"id": "leaf", "load": "livestock or vehicle push", "status": "observed, degree VOID", "matched_on": null, "candidates": [], "observed_by": ["vehicle push"]}, {"id": "leaf", "untied": []}]
=== promise_gap bad numbers ===
promise_gap delivered_fraction 10**400 => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction too large to calculate with: 1000000000000000000000000000...(401 characters)", "'a': how much was delivered?"], "rejected": [{"promise": "a", "field": "delivered_fraction", "value": "1000000000000000000000000000...(401 characters)"}], "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction nan => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not finite: nan", "'a': how much was delivered?"], "rejected": [{"promise": "a", "field": "delivered_fraction", "value": "nan"}], "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction inf => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not finite: inf", "'a': how much was delivered?"], "rejected": [{"promise": "a", "field": "delivered_fraction", "value": "inf"}], "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction True => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction true/false, not a number: True", "'a': how much was delivered?"], "rejected": [{"promise": "a", "field": "delivered_fraction", "value": "True"}], "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== match_rates order ===
match_rates b dated before a => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": "VOID", "note": "capture b is dated before capture a: no rate; give the earlier capture first"}]
match_rates missing date key => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": "VOID", "note": "a capture date is missing or unreadable: no rate"}]
=== floor rounding ===
promise_gap unknown beside known gap about 0.4996 => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a", "c"], "gap_units": 0.499, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': how much was delivered?"], "rejected": [], "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== stop_check sentences ===
check 'process heat melts the seal' => classes ['VOID'] | two_meanings ['process'] | matched {}
check 'processing plant' => classes ['VOID'] | two_meanings ['processing'] | matched {}
check 'the laws of thermodynamics' => classes ['VOID'] | two_meanings ['laws'] | matched {}
check 'cost in energy' => classes ['VOID'] | two_meanings ['cost'] | matched {}
check 'the share of load' => classes ['VOID'] | two_meanings ['share'] | matched {}
check 'information about cracks' => classes ['VOID'] | two_meanings ['information'] | matched {}
check 'records show cracking' => classes ['VOID'] | two_meanings ['records'] | matched {}
check 'budget of energy' => classes ['VOID'] | two_meanings ['budget'] | matched {}
check 'classified cracks' => classes ['VOID'] | two_meanings ['classified'] | matched {}
check 'responsible for the load' => classes ['VOID'] | two_meanings ['responsible'] | matched {}
check 'state law requires a permit' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['state law']}
check 'approval process paperwork' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['approval process', 'paperwork']}
check 'risk of steel fracture' => classes ['VOID'] | two_meanings ['risk'] | matched {}
check risk + named limit => classes ['VOID'] | physical_limit.verdict STOP | two_meanings ['risk']
```

### at 95af558a (rerun 2026-12-26, base, for comparison)

```
=== edge guards ===
split_clusters(None) => "EXC TypeError: 'NoneType' object is not iterable"
split_clusters(one fact) => {"clusters": ["x"], "verdict": "LINKED"}
encoder_loss(None, ['a']) => "EXC TypeError: 'NoneType' object is not iterable"
encoder_loss(['a'], None) => "EXC TypeError: argument of type 'NoneType' is not iterable"
encoder_loss(['a'], []) => {"carried": [], "dropped": ["a"], "verdict": "LOSSY: the reader receives only the carried channels", "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
root_cause(chain, 3) => "EXC IndexError: list index out of range"
root_cause(chain, True) => {"applied_to": "mid", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
root_cause(chain, 1.0) => "EXC TypeError: list indices must be integers or slices, not float"
root_cause(chain, 0) => {"applied_to": "symptom", "applied_level": "VOID", "upstream_fix": "VOID", "upstream_fix_level": "VOID", "verdict": "VOID", "chain_backward": ["symptom", "mid", "root"]}
=== scanner sentences ===
SCAN gate_leaf 'at the moment nothing is wrong' => [{"id": "leaf", "untied": null}]
SCAN post 'at the moment nothing is wrong' => [{"id": "hinge_post", "load": "moment from the gate leaf (hinge post)", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": null}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": null}]
SCAN gate_leaf 'she pushed back on the idea' => [{"id": "leaf", "untied": null}]
SCAN clasp 'she pushed back on the idea' => [{"id": "clasp", "untied": null}]
SCAN post 'heavy frost on the post' => [{"id": "hinge_post", "load": "frost heave", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": null}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": null}]
SCAN gate_leaf 'cycle path nearby' => [{"id": "leaf", "untied": null}]
SCAN gate_leaf 'mass production' => [{"id": "leaf", "untied": null}]
SCAN gate_leaf 'no vehicle damage seen' => [{"id": "leaf", "untied": null}]
SCAN gate_leaf 'vehicle push' => [{"id": "leaf", "untied": null}]
SCAN gate_leaf 'vehicle paint temperature' => [{"id": "leaf", "untied": null}]
SCAN gate_leaf 'truck impact force' => [{"id": "leaf", "untied": null}]
SCAN post 'truck impact force' => [{"id": "hinge_post", "load": "impact", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "hinge_post", "untied": null}, {"id": "latch_post", "load": "soil bearing and moisture change", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "latch_post", "untied": null}]
SCAN gate_leaf {'what': 'gravity', 'load': 'wind on the leaf area'} => [{"id": "leaf", "load": "gravity (self weight)", "status": "observed, degree VOID", "matched_on": null, "candidates": null, "observed_by": null}, {"id": "leaf", "untied": null}]
SCAN gate_leaf {'what': 'vehicle push', 'load': 'livestock or vehicle push'} => [{"id": "leaf", "untied": null}]
=== promise_gap bad numbers ===
promise_gap delivered_fraction 10**400 => "EXC OverflowError: int too large to convert to float"
promise_gap delivered_fraction nan => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: nan", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction inf => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: inf", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
promise_gap delivered_fraction True => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a"], "gap_units": 0.0, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': delivered_fraction not a finite number: True", "'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== match_rates order ===
match_rates b dated before a => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": "VOID"}]
match_rates missing date key => "EXC KeyError: 'date'"
=== floor rounding ===
promise_gap unknown beside known gap about 0.4996 => {"verdict": "UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere", "unbacked": ["a", "c"], "gap_units": 0.5, "gap_units_is": "floor", "gap_unknown": ["a"], "void": ["'a': how much was delivered?"], "note": "gap_units = sum of undelivered fractions of unbacked promises with known delivery; a count, not a forecast; promises with unknown delivery or unknown backing (not fully delivered) are listed in gap_unknown, not guessed, and make gap_units a floor"}
=== stop_check sentences ===
check 'process heat melts the seal' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['process']}
check 'processing plant' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['processing']}
check 'the laws of thermodynamics' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['laws']}
check 'cost in energy' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['cost']}
check 'the share of load' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['share']}
check 'information about cracks' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['information']}
check 'records show cracking' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['records']}
check 'budget of energy' => classes ['funding_who_pays'] | two_meanings [] | matched {'funding_who_pays': ['budget']}
check 'classified cracks' => classes ['data_ownership'] | two_meanings [] | matched {'data_ownership': ['classified']}
check 'responsible for the load' => classes ['liability'] | two_meanings [] | matched {'liability': ['responsible']}
check 'state law requires a permit' => classes ['jurisdiction_mandate'] | two_meanings [] | matched {'jurisdiction_mandate': ['law']}
check 'approval process paperwork' => classes ['procedure_admin'] | two_meanings [] | matched {'procedure_admin': ['paperwork', 'process']}
check 'risk of steel fracture' => classes ['liability'] | two_meanings [] | matched {'liability': ['risk']}
check risk + named limit => classes ['liability'] | physical_limit.verdict STOP | two_meanings []
```

### Follow-up at 7d3c0a9f (rerun 2026-12-26)

The first missing-date call used a part present in both captures, and the note was "a capture date is missing or unreadable: no rate". The return's phrase "the dates don't show which capture came first" is the note on a part that is only in one capture when the dates do not show order. Follow-up:

```
match_rates both date keys missing, with parts only in one capture => [{"part": "p1", "similarity": 1.0, "rate_deg_per_year": "VOID", "note": "a capture date is missing or unreadable: no rate"}, {"part": "p3", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in capture b (date VOID): no match, no rate; the dates don't show which capture came first"}, {"part": "p2", "similarity": "VOID", "rate_deg_per_year": "VOID", "note": "only in capture a (date VOID): no match, no rate; the dates don't show which capture came first"}]
soil load: moisture cycle | not observed | []
soil load: frost depth | candidate by words only: confirm by naming the load on the observation | [{'observation': 'heavy frost on the post', 'words': ['frost']}]
soil load: compaction or erosion along the post line | not observed | []
```

## Comparison with the returns

Suite counts match:
- 95af558a: Ran 104 tests, OK (skipped=1). Matches the FAIL return.
- 2a31d4bd: Ran 123 tests, OK (skipped=1). Matches the FAIL return.
- 7d3c0a9f: Ran 140 tests, OK (skipped=1). Matches the PASS return.

X1 replay matches both executed returns on the named checks, including the vehicle-push status change and the earlier-only match_rates note.

Break attempts match the named findings:
- FAIL at 2a31d4bd: the wrong-load sentences mark a load "observed, degree VOID", with the matched words named in the return. X5 sentences still pick a class.
- PASS at 7d3c0a9f: those sentences are candidates, not observed. Naming the load still marks it observed. promise_gap rejects 10**400, nan, inf, and True with a reason. Reversed capture dates give no rate and say to give the earlier capture first. Floor rounding shows gap_units 0.499 and gap_units_is floor. X5 sentences ask which sense, and the settling phrases still pick the class.

No disagreement was found between this rerun and either executed return, once the missing-date note is read on an unmatched part, and once "frost depth" is read on the soil component.

breaks.py source is kept beside the raw output under /workspace/grok-returns/note6-filing/rerun-2026-12-26/.
