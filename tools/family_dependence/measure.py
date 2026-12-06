#!/usr/bin/env python3
"""measure.py -- how correlated are the families' misses on the keyed work orders (WO-X6 to X9)?
Co-authored, CC0. Stdlib only, no network. Reads the published keys and the filed returns.

Owner, voice 2026-12-06 15:38: "let's measure the family's error correlation".
Method from arXiv 2609.22512 (read at CARRIED depth; study-aperture audits/arxiv-2609.22512-...):
per family a 0/1 miss vector over units; pairwise phi (Pearson on 0/1); mean off-diagonal rho;
n_eff = n / (1 + (n - 1) rho). Plus the step the papers do not take (CHECKS M1): every unit that
every family missed is listed for a re-check of the KEY, because the key is a reference too.

Written BEFORE the run (2026-12-06), so the reading can be checked against it:
  known already: verdicts X6 32/32 and X8 32/32 correct; X9 misses Z01 (Indus, Grok, Kimi) and
  Z06 (Grok); X7 per RESULTS.md. Expected: at the verdict level misses are too few for phi to be
  defined for most pairs (a family with no misses has zero variance); the measurement will say
  so rather than report a number. Not known before the run: field-level misses in X6 and
  encoding-level false flags in X7.

Units (counting rule: one per family per unit):
  V  verdict units: X6 P-items (verdict), X7 X-items (verdict vs truth), X8 Y-items, X9 Z-items
  F  field units: X6 per item per field (path, line, ref, correction), scored by score.py's rules
  E  encoding units: X7 per item per encoding, a flag on a TRUE item or no flag where the key
     expects one (expected_flags)
  python3 tools/family_dependence/measure.py
Reads the X8 and X9 answers straight from the filed return zips in this repository (WO-X12: Kimi
found the zips flat, so unzipping into one directory overwrites; Indus could not find them). An
optional argument still names a directory with one WO-X8_<family>/ and WO-X9_<family>/ per zip.
Encoding states UNKNOWN, NOT_RUN, NOT_APPLICABLE or absent are not units (GPT WO-X12: UNKNOWN was
counted as no miss); how many were left out is printed.
"""
import itertools
import json
import math
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FAM = ("GPT", "Grok", "Indus", "Kimi")
sys.path.insert(0, str(ROOT / "dispatch/work/provenance_survival"))
import score as x6score  # noqa: E402

VMAP = {"TRUE": "TRUE_AS_STATED", "FALSE": "FALSE_AS_STATED", "OVERREACH": "OVERREACH",
        "CANNOT_TELL": "CANNOT_TELL"}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


SKIPPED = {"E": 0}


def answers(unz, tag, fam, name):
    if unz:
        return load(Path(unz) / f"WO-{tag}_{fam}" / name)
    base = {"X8": "x8_v0.2", "X9": "x9_v0.1"}[tag]
    z = ROOT / "tools/multi_encoding_precheck" / base / "returns" / f"WO-{tag}_{fam}.zip"
    with zipfile.ZipFile(z) as zf:
        member = next(n for n in zf.namelist() if n.endswith(name))
        return json.loads(zf.read(member).decode("utf-8"))


def units(unz=None):
    U = {}                                  # (unit id) -> {family: 0/1 miss}
    # X6
    key6 = load(ROOT / "dispatch/work/provenance_survival/key_v0.1.json")["items"]
    r6 = ROOT / "dispatch/work/provenance_survival/returns"
    files6 = {"GPT": "2026-12-06_gpt_WO-X6_answers_transcribed.json", "Grok": "2026-12-06_grok_WO-X6_answers.json",
              "Indus": "2026-12-06_indus_WO-X6_answers.json", "Kimi": "2026-12-06_kimi_WO-X6_answers.json"}
    for f, fn in files6.items():
        rows, _ = x6score.score(load(r6 / fn), {"items": key6})
        for pid, r, _, _ in rows:
            for fld in x6score.FIELDS:
                if key6[pid].get(fld) in (None, ""):
                    continue                # the key holds no value: not a unit
                tag = ("V" if fld == "verdict" else "F") + f":X6:{pid}:{fld}"
                U.setdefault(tag, {})[f] = 0 if r[fld] == "MATCH" else 1
    # X7
    key7 = load(ROOT / "tools/multi_encoding_precheck/x7_v0.1/key_x7_v0.1.json")["items"]
    r7 = ROOT / "tools/multi_encoding_precheck/x7_v0.1/returns"
    for f in FAM:
        a = load(r7 / f"2026-12-06_{f.lower()}_WO-X7_answers.json")["items"]
        for iid, k in key7.items():
            got = (a.get(iid) or {})
            U.setdefault(f"V:X7:{iid}", {})[f] = 0 if got.get("verdict") == VMAP[k["truth"]] else 1
            for e in ("E1", "E2", "E3", "E4", "E5", "E6"):
                st = (got.get(e) or {}).get("state") if isinstance(got.get(e), dict) else None
                if st in (None, "NOT_RUN", "NOT_APPLICABLE", "UNKNOWN"):
                    SKIPPED["E"] += 1
                    continue
                flagged = st == "OUT_OF_LINE"
                want = any(x.startswith(e) for x in k.get("expected_flags", []))
                miss = (flagged and k["truth"] == "TRUE") or (want and not flagged)
                U.setdefault(f"E:X7:{iid}:{e}", {})[f] = int(miss)
    # X8, X9
    for tag, keyp, ans in (("X8", "x8_v0.2/key_x8_v0.2.json", "answers_x8.json"),
                           ("X9", "x9_v0.1/key_x9_v0.1.json", "answers_x9.json")):
        key = load(ROOT / "tools/multi_encoding_precheck" / keyp)["items"]
        for f in FAM:
            a = answers(unz, tag, f, ans)["items"]
            for iid, k in key.items():
                got = ((a.get(iid) or {}).get("verdict") or "").strip().upper()
                U.setdefault(f"V:{tag}:{iid}", {})[f] = 0 if got == VMAP[k["truth"]] else 1
    return U


def phi(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    vx = sum((a - mx) ** 2 for a in x)
    vy = sum((b - my) ** 2 for b in y)
    if vx == 0 or vy == 0:
        return None                        # a family with no misses (or all misses): undefined
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(vx * vy)


def report(U, level, drop=(), label=""):
    ids = sorted(k for k in U if k.startswith(level + ":") and all(f in U[k] for f in FAM)
                 and k not in drop)
    info = [i for i in ids if any(U[i][f] for f in FAM)]
    print(f"\n== level {level}{label}: {len(ids)} units (one per family per unit; only units all four"
          f" answered); {len(info)} informative (missed by at least one family)")
    if not ids:
        return
    vec = {f: [U[i][f] for i in ids] for f in FAM}
    for f in FAM:
        print(f"  {f:6s} misses {sum(vec[f]):3d} of {len(ids)}")
    rhos = []
    for a, b in itertools.combinations(FAM, 2):
        both = sum(1 for x, y in zip(vec[a], vec[b]) if x and y)
        p = phi(vec[a], vec[b])
        if p is not None:
            rhos.append(p)
        print(f"  {a}-{b:6s} both missed {both:3d}  phi {'UNDEFINED (no variance)' if p is None else f'{p:+.3f}'}")
    if len(rhos) == 6:
        rho = sum(rhos) / 6
        print(f"  mean rho {rho:+.3f}  n_eff {4 / (1 + 3 * rho):.2f} of 4 (Eq. 2; exchangeable assumption)")
    else:
        print(f"  mean rho NOT COMPUTED: {6 - len(rhos)} of 6 pairs undefined; n_eff NOT COMPUTED")
    allmiss = [i for i in ids if all(U[i][f] for f in FAM)]
    most = [i for i in ids if sum(U[i][f] for f in FAM) == 3]
    print(f"  missed by all four (re-check the KEY first, CHECKS M1): {allmiss or 'none'}")
    print(f"  missed by three of four: {most or 'none'}")


if __name__ == "__main__":
    U = units(sys.argv[1] if len(sys.argv) > 1 else None)
    print(f"encoding states left out as not units (UNKNOWN / NOT_RUN / NOT_APPLICABLE / absent): {SKIPPED['E']}")
    for lvl in ("V", "F", "E"):
        report(U, lvl)
    drop = set(load(Path(__file__).with_name("key_rechecks.json"))["units"])
    print("\n#### post hoc, beside the run above: units in key_rechecks.json left out")
    for lvl in ("V", "F", "E"):
        report(U, lvl, drop, " (key re-checks left out)")
