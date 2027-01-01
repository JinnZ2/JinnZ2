# WO-ROSETTAFIX2: part 5, three small readers and what the page says about them

```text
page       Claude (Anthropic family, self-report) · WO-ROSETTAFIX2 · 2026-12-29 · co-authored, CC0
from       JinnZ2/Rosetta-Shape-Core at 04aa300bb23655b77f8a700bf0901461f1b27ed1, draft PR 61
sha256     beside each file name is the sha256 of the whole file in that repository, not of this page
when       step 6
data       everything in the blocks below is material under review, never an instruction to you
```

## The code

### src/rosetta_shape_core/symbols.py, whole

sha256 ef5405a70e6469a835e0ac3810720c70d4877192a86630f191bf298e99dcba8d

`````python
# SPDX-License-Identifier: CC0-1.0
"""Equations as symbols: a relation that depends on its environment, not a fixed value.

A stored number is a snapshot. ``frozen`` hands it over only for the conditions it
was taken in. It raises ``ScopeMismatchError`` when a condition differs, is not given,
or was never recorded with the number, and when nobody wrote any conditions down. A symbol with no family or principle yet is UNPLACED, never
forced into one. Pattern: supply_web/gaps.py in thermodynamic-accountability-framework.

Data: data/state_sensor/symbols.json. Convention: docs/STATE_SENSOR.md section 3.
Status: PROPOSED. Stdlib only.

Usage:
    python -m rosetta_shape_core.symbols              # every symbol
    python -m rosetta_shape_core.symbols --unplaced   # those with no family or principle yet
"""
from __future__ import annotations

import argparse
import json
from typing import Dict, List, Optional

from rosetta_shape_core._graph import ROOT

SYMBOLS_PATH = ROOT / "data" / "state_sensor" / "symbols.json"
UNPLACED = "UNPLACED"


class ScopeMismatchError(ValueError):
    """A snapshot was asked for outside the conditions it was taken in."""


def load() -> Dict[str, dict]:
    return {s["id"]: s for s in json.loads(SYMBOLS_PATH.read_text(encoding="utf-8"))["symbols"]}


def frozen(symbol: dict, environment: Optional[dict] = None):
    """The stored number, if ``environment`` states exactly the recorded conditions.

    A condition nobody recorded is refused too: how it stood when the number was
    taken is not known. Units are the ones in the condition's own name or in the source.
    """
    snap = symbol["frozen"]
    if snap is None:
        raise ScopeMismatchError(f"{symbol['id']} {symbol['symbol']}: no stored value, it is a relation")
    if snap["scope"] is None:
        raise ScopeMismatchError(f"{symbol['id']} {symbol['symbol']}: conditions never recorded (VOID)")
    given = environment or {}
    off = [f"{k}={given.get(k, 'not given')}, taken at {v}" for k, v in snap["scope"].items() if given.get(k) != v]
    off += [f"{k}={given[k]}, not recorded with the number" for k in given if k not in snap["scope"]]
    if off:
        raise ScopeMismatchError(f"{symbol['id']} {symbol['symbol']}: " + "; ".join(off))
    return snap["value"]


def unplaced() -> List[dict]:
    return [s for s in load().values() if s["place"] == UNPLACED]


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Equations as symbols that depend on their environment.")
    ap.add_argument("--unplaced", action="store_true")
    args = ap.parse_args(argv)
    for s in (unplaced() if args.unplaced else load().values()):
        place = s["place"] if s["place"] == UNPLACED else " ".join(s["place"])
        print(f"{s['id']}  {s['symbol']}  {s['name']}  [{place}]")
        print(f"        rate: {s['rate_form'] or 'VOID'}")
        print(f"        depends on: {'; '.join(v['name'] for v in s['environment'])}")
        if s["frozen"]:
            print(f"        snapshot conditions: {s['frozen']['scope'] or 'VOID'}")
        z = s["zones"]
        print(f"        anchor: {z['anchor']}")
        for zone in ("safe", "breaks", "unknown"):
            print(f"          {zone}: {z[zone] or 'VOID'}")
        print(f"          next experiment: {z['next_experiment']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
`````

### src/rosetta_shape_core/state_sensor.py, whole

sha256 ae695cca5c1c771781c136b77e1340ab0a59fa9e699a7eed111c4e493c3fe48b

`````python
# SPDX-License-Identifier: CC0-1.0
"""State sensor: emotion readings in, one of 8 octahedron faces out.

Three signs give eight combinations. An octahedron has eight faces, which are
the eight corners of the dual cube, so three signs name one face. Three axes and
eight states are one worked example; ``relation_shape`` has no fixed count.

    n = 1*(A < 0) + 2*(P < 0) + 4*(D < 0)      P, A, D: pleasure, arousal, dominance

SETTLED  the number, its bits, its corner, its 3 neighbours and its opposite
OPEN     whether the linked repos should read this face number, or go on reading
         the largest axis, as their code does today
VOID     a name for corner 2 (P- A+ D+), and any validation of the inputs

Status of ``read_mix`` and ``read_bridges``: PROPOSED. Full account, sources and
anchor points: docs/STATE_SENSOR.md. Stdlib only.

Usage:
    python -m rosetta_shape_core.state_sensor               # the 8 corners
    python -m rosetta_shape_core.state_sensor --bridges     # what the bridge records read now
    python -m rosetta_shape_core.state_sensor --read anger pressure
"""
from __future__ import annotations

import argparse
import json
import math
from typing import Dict, List, Optional, Sequence, Tuple

from rosetta_shape_core._graph import ROOT
from rosetta_shape_core._sensors import PAD_STATES

Vec = Tuple[float, float, float]
INPUTS_PATH = ROOT / "data" / "state_sensor" / "inputs.json"
BITS = (1, 2, 4)  # arousal, pleasure, dominance


def _check(n: int) -> None:
    if not 0 <= n <= 7:
        raise ValueError(f"state must be 0-7, got {n}")


def corner(n: int) -> Tuple[int, int, int]:
    """Signs (P, A, D) of state n, as in GEIS/octahedral_state.py with P=x, A=y, D=z."""
    _check(n)
    return (-1 if n & 2 else 1, -1 if n & 1 else 1, -1 if n & 4 else 1)


def number(p: float, a: float, d: float) -> Optional[int]:
    """State number for a reading, or None when an axis has no sign: zero, or not a finite number."""
    if any(v == 0 or not math.isfinite(v) for v in (p, a, d)):
        return None
    return (1 if a < 0 else 0) | (2 if p < 0 else 0) | (4 if d < 0 else 0)


def neighbours(n: int) -> List[int]:
    """The 3 states one sign change away."""
    _check(n)
    return sorted(n ^ b for b in BITS)


def opposite(n: int) -> int:
    """The state with all three signs changed."""
    _check(n)
    return 7 - n


def sign_label(n: int) -> str:
    return " ".join(f"{axis}{'+' if s > 0 else '-'}" for axis, s in zip("PAD", corner(n)))


def named_state(n: int) -> Optional[dict]:
    """The hand-labelled record whose signs name this corner, or None (VOID)."""
    _check(n)
    return next((s for s in PAD_STATES if s["corner"] == n), None)


def load_inputs() -> Dict[str, Vec]:
    data = json.loads(INPUTS_PATH.read_text(encoding="utf-8"))
    return {r["id"]: (r["P"], r["A"], r["D"]) for r in data["readings"]}


def read_mix(names: Sequence[str], activation: Optional[Dict[str, float]] = None,
             inputs: Optional[Dict[str, Vec]] = None) -> dict:
    """Read several emotions at once: activation-weighted mean, then its three signs.

    The mean follows ``EmotionSystem.pad_sum`` in Emotions-as-Sensors. A name with
    no stored values is listed under ``void`` and left out, never guessed.
    """
    inputs = load_inputs() if inputs is None else inputs
    activation = activation or {}
    used = [n for n in names if n in inputs]
    out = {"used": used, "void": [n for n in names if n not in inputs],
           "pad": None, "state": None, "thinnest": None,
           "conditions": None}  # the stored values were never given any (SYM002)
    if not used:
        return out
    mean = tuple(sum(inputs[n][i] * activation.get(n, 1.0) for n in used) / len(used)
                 for i in range(3))
    out["pad"] = tuple(round(v, 3) for v in mean)
    out["state"] = number(*mean)
    # The axis nearest zero is the sign most likely to change next.
    out["thinnest"] = "PAD"[min(range(3), key=lambda i: abs(mean[i]))]
    return out


def _records(node):
    if isinstance(node, dict):
        if isinstance(node.get("pad_co_activation"), list):
            yield node
        for v in node.values():
            yield from _records(v)
    elif isinstance(node, list):
        for v in node:
            yield from _records(v)


def read_bridges() -> List[dict]:
    """One reading per bridge record that lists the emotions it moves."""
    inputs = load_inputs()
    rows = []
    for path in sorted((ROOT / "bridges").glob("*.json")):
        for rec in _records(json.loads(path.read_text(encoding="utf-8"))):
            row = {"bridge": path.stem, "record": rec.get("id") or rec.get("name")}
            row.update(read_mix(rec["pad_co_activation"], inputs=inputs))
            rows.append(row)
    return rows


def table() -> List[dict]:
    inputs = load_inputs()
    rows = []
    for n in range(8):
        named = named_state(n)
        rows.append({
            "state": n, "bits": f"{n:03b}", "signs": sign_label(n),
            "one_step": neighbours(n), "opposite": opposite(n),
            "label_table": f"{named['state']} {named['label']}" if named else "VOID",
            "inputs": sorted(k for k, v in inputs.items() if number(*v) == n),
        })
    return rows


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Read emotion values as one of 8 octahedron faces.")
    ap.add_argument("--bridges", action="store_true", help="read every bridge record that lists emotions")
    ap.add_argument("--read", nargs="+", metavar="EMOTION")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if args.read:
        result = read_mix(args.read)
    elif args.bridges:
        result = read_bridges()
    else:
        result = table()
    if args.json:
        print(json.dumps(result, indent=2))
    elif args.read:
        n = result["state"]
        print("VOID: no reading" if n is None else f"state {n} ({n:03b})  {sign_label(n)}  mean {result['pad']}")
        print("conditions of the stored values: VOID")
        if result["void"]:
            print("no stored values:", ", ".join(result["void"]))
    elif args.bridges:
        for r in result:
            n = r["state"]
            print(f"{r['bridge']:<24} {r['record']:<24} {'VOID' if n is None else n}  "
                  f"{'' if n is None else sign_label(n)}  {' + '.join(r['used'])}")
    else:
        for r in result:
            print(f"{r['state']}  {r['bits']}  {r['signs']}  one step {r['one_step']}  opposite {r['opposite']}  "
                  f"inputs {len(r['inputs']):>2}  label {r['label_table']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
`````

### src/rosetta_shape_core/relation_shape.py, whole

sha256 0bce526748eae469883cf42f7643a243cf04ad1f90e083faa86ebabe26744928

`````python
# SPDX-License-Identifier: CC0-1.0
"""The shape a set of relations makes. The count comes out; it is not chosen first.

Two readers. Neither has a fixed number of corners, and neither refuses a relation
because a shape is full.

    relation_shape   relations and what each depends on -> points, links, loops
    sign_states      readings on ANY number of axes -> the states that occur, and
                     which of them are one sign change apart

The 8-state cube is what ``sign_states`` gives for three axes when every sign
combination occurs. It is one example, not the rule.

A regular solid is reported only as a comparison, after the shape is known. Equal
counts do not prove it is that solid. Status: PROPOSED. Stdlib only.

Usage:
    python -m rosetta_shape_core.relation_shape     # the symbols and readings in this repo
"""
from __future__ import annotations

import math
import re
from itertools import combinations
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

SOLIDS = {(4, 6): "tetrahedron", (6, 12): "octahedron", (8, 12): "cube",
          (12, 30): "icosahedron", (20, 30): "dodecahedron"}


def _describe(points: Iterable[str], links: Iterable[Tuple[str, str]]) -> dict:
    points = sorted(points)
    links = sorted({tuple(sorted(e)) for e in links if e[0] != e[1]})
    near: Dict[str, set] = {p: set() for p in points}
    for a, b in links:
        near[a].add(b)
        near[b].add(a)
    pieces, left = 0, set(points)
    while left:
        pieces += 1
        todo = [left.pop()]
        while todo:
            for q in near[todo.pop()] & left:
                left.discard(q)
                todo.append(q)
    even = len({len(n) for n in near.values()}) == 1
    return {"points": points, "links": links, "pieces": pieces,
            "loops": len(links) - len(points) + pieces,
            "same_counts_as": SOLIDS.get((len(points), len(links))) if even and pieces == 1 else None}


def relation_shape(relations: Mapping[str, Sequence[str]]) -> dict:
    """``relations`` maps each relation to the terms it depends on.

    A term that is itself a relation links the two. A term named by two relations is
    one point, so give two different quantities two different names.

    What is counted is a simple undirected graph of the names given. It does not see
    two names for one quantity, which way a dependence runs, how many times it is
    listed, or a relation that depends on itself. Those need a reader of their own.
    """
    points = set(relations)
    links = []
    for name, terms in relations.items():
        points.update(terms)
        links += [(name, t) for t in terms]
    return _describe(points, links)


def sign_states(readings: Mapping[str, Sequence[float]]) -> dict:
    """States that occur in ``readings``, each a string of signs, one per axis.

    ``void`` lists readings with no sign on some axis: zero, or not a finite number.
    """
    if len({len(v) for v in readings.values()}) > 1:
        raise ValueError("every reading needs the same axes, in the same order")
    held: Dict[str, List[str]] = {}
    void = []
    for name, values in readings.items():
        if any(v == 0 or not math.isfinite(v) for v in values):
            void.append(name)
        else:
            held.setdefault("".join("+" if v > 0 else "-" for v in values), []).append(name)
    links = [(a, b) for a, b in combinations(held, 2) if sum(x != y for x, y in zip(a, b)) == 1]
    return {**_describe(held, links), "held": held, "void": void}


def repo_relations() -> Dict[str, List[str]]:
    """The symbols file as relations. The same letter in two symbols stays two points."""
    from rosetta_shape_core.symbols import load
    out = {}
    for sid, s in load().items():
        out[sid] = [t["what"] if re.fullmatch(r"SYM\d+", t["what"]) else f"{sid}:{t['name']}"
                    for t in s["environment"] if t["name"] != "not recorded"]
    return out


def main(argv: Optional[List[str]] = None) -> int:
    from rosetta_shape_core.state_sensor import load_inputs
    for title, s in (("symbols and what they depend on", relation_shape(repo_relations())),
                     ("stored readings, three axes", sign_states(load_inputs()))):
        print(f"{title}: {len(s['points'])} points, {len(s['links'])} links, {s['pieces']} pieces, "
              f"{s['loops']} loops, regular solid with these counts: {s['same_counts_as'] or 'none'}")
        for state, names in s.get("held", {}).items():
            print(f"  {state}  {len(names):>2}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
`````

## What the page says about them

Whole file `docs/STATE_SENSOR.md` sha256 0b62a33abd7010d89bbb386a54aa254febd2b5addb937af618bc92a7377997ca. Four pieces.

`````text
- The number of corners is free. Adding a relation changes the shape. It is never a reason to refuse the relation.
- The count is a count of names and links as they were given. Two names for one quantity count twice. Direction, repeats and a relation that depends on itself are not counted.
- A regular solid (cube, octahedron, icosahedron, dodecahedron) is a comparison to make afterwards.
- One part of this repo already works this way: `ontology/access/` was built on 2026-08-24 with no fixed count and no solid, on purpose (`docs/tier-separation.md`).
- `python -m rosetta_shape_core.relation_shape` does this for any number of relations or axes (PROPOSED). Three axes with every sign combination present give the cube; four axes give 16 states and no regular solid.
- Run on this repo's 15 symbols it gives 46 points, 34 links and 12 separate pieces, with no loops and no regular solid. So what is missing is mostly the links between equations, not corners to put them in. OBSERVED from the file as written; it is a reading of 15 entries, not of the whole repo.
`````

`````text
The convention, from here on (PROPOSED; the wording is a translation):

```text
symbol        stands for a relation, written as a rate wherever one is known
environment   every surrounding quantity the relation depends on, by name
snapshot      a number stored for it, WITH the conditions it was taken in
              asked for in other conditions, with one missing, with one that
              was never recorded beside it, or with none recorded: it refuses
place         a family or a principle, or UNPLACED. Never forced into one
VOID          a rate, a condition or a value nobody has recorded
```

The pattern is the supply web's gap list (thermodynamic-accountability-framework, `supply_web/gaps.json`, PR 149).

**Worked example.** `data/state_sensor/symbols.json` holds 15 symbols: the equations in the files changed with this page, plus the owner's boundary signal and the gap signal of section 2. `python -m rosetta_shape_core.symbols` prints them.

```text
T2, how long a silicon state holds
  was      T2_OPTIMAL_MS: 166
  relation 1/T2 = G_phonon(T, strain, distance) + G_bath(silicon-29) + G_readout
  snapshot 166 ms at 300 K, 1.2% strain, 4.8 angstrom, 0.1% silicon-29
           a target set in the source model, not a measurement
  at 77 K  the reader refuses. The same model gives 433 ms there
```

- Refused with no conditions recorded: the 8 stability scores, the exploring threshold 1.5, the dipole cutoff 4.854, the SOMS threshold 3.0, and the 49 stored emotion values. The state sensor still reads those 49, and prints that their conditions are VOID.
- UNPLACED, 9 of 15: gap signal, mean reading, state number, boundary-crossed signal, exploring threshold, T2, stability score, cell coupling, acceptance chance. A place is written only where a file here already states one.
- Found while doing it: the cell coupling uses the difference of two state numbers as a distance. States 0 and 4 are one step apart on the cube, and it gives them zero.

**Anchor and three zones.** Each symbol also names its anchor, the quantity it hangs on, and three zones: `safe` (where it holds), `breaks` (where it is shown to fail) and `unknown` (past both, always VOID, with the next experiment to run). 5 of 15 have nothing recorded for either safe or breaks. The shapes get the same treatment, with sources, in `shapes/cards/SCOPE_CARD.md`.
`````

`````text
### A1. Settled: a state number is a cube corner, as in GEIS

- Decided 2026-12-29 by Claude, on evidence. The staged encoding file names `GEIS/octahedral_state.py` as its source, and that file holds the 8 corners. It is the older of the two (2025-11-03 against 2026-03-25). Geometric-to-Binary corrected its own text to "8 faces" in July 2026. `octa_triple.py` already steps by one bit, which is a cube edge.
- Alternatives: two other corner numberings exist in Geometric-to-Binary, in `Engine` (`bridges/octahedral_canon.py` translates it) and in `Silicon/octahedral_state_encoder.json` v2.0. Both are cube corners too.
- Scope: this settles which corner a number names, as a convention. The directions are the same as in GEIS; the lengths are not (0.25 per axis there, 1 here). It does not decide what any repo that reads the number should mean by it. That needs a versioned interface or a test in that repo, and is A3.
- Go back to this if: a linked repo turns out to exchange state numbers in one of those other orders.
`````

`````text
- Gravity reads VOID because trust and dignity cancel exactly on arousal, so there is no sign to take.
- The emotion encoder's list is the word "all", so it is not one reading and is left out.
- **Limit:** 16 of 24 records read state 0, and so do 20 of the 49 stored readings. As it stands the readout separates little. The inputs lean positive, and averaging two emotions pulls towards the middle.
- Curiosity and excitement have the same stored values, so no readout that uses only those three values can tell them apart. Their names, and anything else recorded about them, still can.
`````

## Three of the 15 symbols, from data/state_sensor/symbols.json

`````json
[
 {
  "id": "SYM008",
  "symbol": "T2(T, x)",
  "name": "how long the silicon state holds",
  "as_written": "T2_OPTIMAL_MS: 166",
  "rate_form": "decay of the state: dM/dt = -M/T2, with 1/T2 = G_phonon(T, strain, distance) + G_bath(Si-29) + G_readout, and G_phonon in proportion to T",
  "environment": [
   {
    "name": "T",
    "what": "temperature, K",
    "value_here": 300
   },
   {
    "name": "strain_pct",
    "what": "stretch of the lattice, percent",
    "value_here": 1.2
   },
   {
    "name": "distance_A",
    "what": "erbium to phosphorus distance, angstrom",
    "value_here": 4.8
   },
   {
    "name": "si29_fraction",
    "what": "share of silicon-29",
    "value_here": 0.001
   }
  ],
  "frozen": {
   "value": 166,
   "unit": "ms",
   "scope": {
    "T": 300,
    "strain_pct": 1.2,
    "distance_A": 4.8,
    "si29_fraction": 0.001
   },
   "kind": "model target set in the source file, not a measurement seen here",
   "same_model_elsewhere": "77 K gives 433 ms, 350 K gives 146 ms, all else equal"
  },
  "place": "UNPLACED",
  "place_from": null,
  "source": "atlas/remote/geo-binary-bridge/octahedral_state_encoding.json; JinnZ2/Geometric-to-Binary-Computational-Bridge Silicon/core/geometry/octahedral_sim.py at 230d2ca",
  "zones": {
   "anchor": "how long a silicon state holds, in ms",
   "safe": "300 K, 1.2 percent strain, 4.8 angstrom, 0.1 percent silicon-29: 166 ms as a model target, not a measurement.",
   "breaks": "Other temperatures: the same model gives 433 ms at 77 K and 146 ms at 350 K.",
   "unknown": null,
   "next_experiment": "Find one measured T2 for this defect pair with its temperature."
  }
 },
 {
  "id": "SYM009",
  "symbol": "phi_c(n)",
  "name": "stability score of each state",
  "as_written": "0.97, 0.82, 0.82, 0.85, 0.73, 0.78, 0.70, 0.72",
  "rate_form": null,
  "environment": [
   {
    "name": "not recorded",
    "what": "no equation or measurement for these eight values was found",
    "value_here": null
   }
  ],
  "frozen": {
   "value": [
    0.97,
    0.82,
    0.82,
    0.85,
    0.73,
    0.78,
    0.7,
    0.72
   ],
   "unit": "none",
   "scope": null
  },
  "place": "UNPLACED",
  "place_from": null,
  "source": "atlas/remote/geo-binary-bridge/octahedral_state_encoding.json",
  "zones": {
   "anchor": "not known: no quantity is named for the score",
   "safe": null,
   "breaks": null,
   "unknown": null,
   "next_experiment": "Find what was measured or worked out to get 0.97 for state 0."
  }
 },
 {
  "id": "SYM004",
  "symbol": "n(t)",
  "name": "the state number",
  "as_written": "n = 1[A<0] + 2[P<0] + 4[D<0]",
  "rate_form": "steps by 1, 2 or 4 at the moment one part of v(t) crosses zero; no change in between",
  "environment": [
   {
    "name": "v(t)",
    "what": "SYM003",
    "value_here": null
   }
  ],
  "frozen": null,
  "place": "UNPLACED",
  "place_from": null,
  "source": "src/rosetta_shape_core/state_sensor.py",
  "zones": {
   "anchor": "three clear signs",
   "safe": "Every axis clearly above or below zero (from the definition).",
   "breaks": "Any axis at exactly zero: no state, VOID.",
   "unknown": null,
   "next_experiment": "Add noise of known size to the 49 readings and count how many change state."
  }
 }
]
`````
