#!/usr/bin/env python3
"""
Claim-codec generation trials (WO-CLAIMGAP1 follow-up).

Runs every candidate claim-codec generation found in the JinnZ2 ecosystem
against every repo's real .claims lines and prints pass/fail per acceptance
criterion. It records results only. It does not select a generation.

Candidate generations are reimplemented here faithfully from the shipped
CLAIM_SCHEMA.py / claim_schema.py files, at the heads pinned in the
WO-CLAIMGAP1 returns (see README.md, provenance section). Where a shipped
codec fails loudly (struct.error) or silently (Mandala's truncating mask,
min() clamps), this harness reproduces that behavior on purpose: a criterion
that cannot catch the shipped silent loss would be a bad criterion.

Stdlib only. Python 3.9+.

Usage:
    python3 harness.py                     # fixture claim sets only
    python3 harness.py --extra name=path    # add a claim set (e.g. a local
                                            # clone of the private
                                            # experiments repo)
    python3 harness.py --verbose           # per-claim detail
"""

from __future__ import annotations

import argparse
import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)

# --------------------------------------------------------------------------
# Claim model (Layer 2 line format: id|rate|bounds|cond|rel|fail|meas|cyc)
# --------------------------------------------------------------------------

CYCLE_ENUM = {
    0: "instantaneous", 1: "diurnal", 2: "seasonal", 3: "annual",
    4: "generational", 5: "century", 6: "geologic",
}


class LineFormatError(Exception):
    pass


def parse_claims_file(path):
    """Parse a .claims file. Returns (claims, lenient, malformed).

    A malformed line is recorded, never silently skipped-in-place: the
    (lineno, reason) pair is returned so the report can show it. Lines with
    too many pipe fields (a '|' inside the rate, e.g. Mandala's energy_min)
    are ALSO repaired leniently (extra pieces rejoined into the rate) and
    returned separately: the shipped tables were built from those tokens in
    line order, so vocabulary indices match the real CLAIM_TABLE.json only
    when the lenient claims sit at their line position in table building.
    Codec trials run on the strictly parsed claims only.

    Returns (claims, lenient, ordered, malformed) where ordered is every
    claim, strict and lenient, in line order (table building only).
    """
    claims, lenient, ordered, malformed = [], [], [], []
    with open(path, encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) > 8:
                malformed.append((lineno, "%d pipe fields (want 8); rate "
                                         "contains '|'" % len(parts)))
                repaired = ([parts[0]] + ["|".join(parts[1:-6])]
                            + parts[-6:])
                rc = _claim_from_fields(repaired)
                lenient.append(rc)
                ordered.append(rc)
                continue
            if len(parts) < 8:
                malformed.append((lineno, "%d pipe fields (want 8)" % len(parts)))
                continue
            try:
                c = _claim_from_fields(parts)
            except ValueError:
                malformed.append((lineno, "cyc %r not an int" % parts[7]))
                continue
            claims.append(c)
            ordered.append(c)
    return claims, lenient, ordered, malformed


def _claim_from_fields(parts):
    cyc = int(parts[7]) if parts[7].strip() else 0
    return {
        "id": parts[0],
        "rate": parts[1],
        "bounds": parts[2],
        "cond": [c for c in parts[3].split(",") if c],
        "rel": [r for r in parts[4].split(",") if r],
        "fail": [x for x in parts[5].split(",") if x],
        "meas": [m for m in parts[6].split(",") if m],
        "cyc": cyc,
    }


def claim_line(c):
    return "|".join([c["id"], c["rate"], c["bounds"], ",".join(c["cond"]),
                     ",".join(c["rel"]), ",".join(c["fail"]),
                     ",".join(c["meas"]), str(c["cyc"])])


# --------------------------------------------------------------------------
# Candidate generations, as shipped (provenance in README.md)
# --------------------------------------------------------------------------

def crc32_id(s):
    return zlib.crc32(s.encode("utf-8")) & 0xFFFFFFFF


def fnv1a_32(s):
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def blake2b_32(s):
    return int(hashlib.blake2b(s.encode("utf-8"), digest_size=4).hexdigest(), 16)


class Generation:
    """One candidate codec generation.

    struct_fmt      shipped struct format
    id_fn           shipped id hash function (None for array-index ids)
    index_ids       True -> id is an index into table["ids"]
    mask_truncate   True -> shipped mask silently truncates (Mandala);
                    False -> full-integer mask, struct raises on overflow
    dynamic_table   True -> _index_or_add grows the table during encode
    no_index_sentinel (GEN-E only) 0xFFFF means "no rate/bounds entry"
    decode_clamps   True -> decode uses min() clamps (Mandala)
    """

    def __init__(self, gid, label, struct_fmt, id_fn=None, index_ids=False,
                 mask_truncate=False, dynamic_table=False,
                 no_index_sentinel=None, decode_clamps=False):
        self.gid = gid
        self.label = label
        self.struct_fmt = struct_fmt
        self.size = struct.calcsize(struct_fmt)
        self.id_fn = id_fn
        self.index_ids = index_ids
        self.mask_truncate = mask_truncate
        self.dynamic_table = dynamic_table
        self.no_index_sentinel = no_index_sentinel
        self.decode_clamps = decode_clamps
        # bit width of the mask fields in the struct (all shipped gens use
        # the same width for every mask field)
        # every shipped format is ">I H H <masks...> B": the 4th field is
        # the first mask field and fixes the mask width
        self.mask_bits = {"B": 8, "H": 16, "I": 32, "Q": 64}[struct_fmt[4]]

    # -- table -----------------------------------------------------------

    def build_table(self, claims):
        """Build the repo-level CLAIM_TABLE from the claim set, first-seen
        order (how every shipped generator builds it)."""
        table = {"rates": [], "bounds": [], "cond": [], "rel": [],
                 "fail": [], "meas": []}
        if self.index_ids:
            table["ids"] = []
        if self.id_fn is not None:
            table["id_lookup"] = {}
        for c in claims:
            if self.index_ids and c["id"] not in table["ids"]:
                table["ids"].append(c["id"])
            if self.id_fn is not None:
                table["id_lookup"][self.id_fn(c["id"])] = c["id"]
            for field in ("rates", "bounds", "cond", "rel", "fail", "meas"):
                key = {"rates": "rate", "bounds": "bounds"}.get(field, field)
                vals = [c[key]] if field in ("rates", "bounds") else c[key]
                for v in vals:
                    if v and v not in table[field]:
                        table[field].append(v)
        return table

    def _idx(self, table, field, value):
        if self.dynamic_table:
            if value not in table[field]:
                table[field].append(value)
            return table[field].index(value)
        if not value and self.no_index_sentinel is not None:
            return self.no_index_sentinel
        try:
            return table[field].index(value)
        except ValueError:
            raise ValueError("value %r not in table[%r]" % (value, field))

    def _mask(self, table, field, values):
        indices = [self._idx(table, field, v) for v in values]
        if self.mask_truncate:
            # Mandala claim_schema._mask, verbatim behavior:
            # "Pack up to 32 indices into a 32-bit bitmask."
            m = 0
            for i in indices[:32]:
                m |= (1 << i)
            return m & 0xFFFFFFFF
        m = 0
        for i in indices:
            m |= (1 << i)
        return m  # struct.pack raises loudly if a bit exceeds the field

    # -- encode / decode ---------------------------------------------------

    def encode(self, claim, table):
        if self.index_ids:
            id_field = table["ids"].index(claim["id"])
        else:
            id_field = self.id_fn(claim["id"])
        rate_idx = self._idx(table, "rates", claim["rate"])
        bounds_idx = self._idx(table, "bounds", claim["bounds"])
        cyc = claim["cyc"]
        if self.mask_truncate:
            cyc = min(cyc, 255)  # Mandala pack_claim
        return struct.pack(
            self.struct_fmt, id_field, rate_idx, bounds_idx,
            self._mask(table, "cond", claim["cond"]),
            self._mask(table, "rel", claim["rel"]),
            self._mask(table, "fail", claim["fail"]),
            self._mask(table, "meas", claim["meas"]),
            cyc)

    def decode(self, blob, table):
        f = struct.unpack(self.struct_fmt, blob)
        id_field, rate_i, bounds_i, cond_m, rel_m, fail_m, meas_m, cyc = f

        def arr(name, i):
            a = table.get(name, [])
            if not a:
                return "?"
            return a[min(i, len(a) - 1)] if self.decode_clamps else a[i]

        if self.index_ids:
            cid = table["ids"][id_field]
        else:
            cid = table["id_lookup"][id_field]
        bits = self.mask_bits

        def unmask(m, name):
            out = []
            for i in range(bits):
                if m & (1 << i):
                    a = table.get(name, [])
                    if self.decode_clamps and i >= len(a):
                        continue
                    out.append(a[i])
            return out

        rate = "" if (self.no_index_sentinel is not None
                      and rate_i == self.no_index_sentinel) else arr("rates", rate_i)
        bounds = "" if (self.no_index_sentinel is not None
                        and bounds_i == self.no_index_sentinel) else arr("bounds", bounds_i)
        return {
            "id": cid, "rate": rate, "bounds": bounds,
            "cond": unmask(cond_m, "cond"), "rel": unmask(rel_m, "rel"),
            "fail": unmask(fail_m, "fail"), "meas": unmask(meas_m, "meas"),
            "cyc": cyc,
        }


GENERATIONS = [
    Generation("GEN-A", "17B, 16-bit masks, crc32 id (JinnZ2 root .claims schema, T2)",
               ">IHHHHHHB", id_fn=crc32_id),
    Generation("GEN-B", "17B, 16-bit masks, array-index id + ids[] table (Regen / earth / AI-Consciousness-Sensors / Emotions family, T3/T6/T7/T10)",
               ">IHHHHHHB", index_ids=True),
    Generation("GEN-C", "25B, 32-bit masks, fnv1a_32 id (geometric-to-binary, T9)",
               ">IHHIIIIB", id_fn=fnv1a_32),
    Generation("GEN-D", "25B, 32-bit masks, blake2b-4 id, truncating mask + clamped decode (Mandala, as shipped, T4)",
               ">IHHIIIIB", id_fn=blake2b_32, mask_truncate=True,
               dynamic_table=True, decode_clamps=True),
    Generation("GEN-E", "41B, 64-bit masks, crc32 id, 0xFFFF no-entry sentinel (Geometric-to-Binary-Computational-Bridge, T1)",
               ">IHHQQQQB", id_fn=crc32_id, no_index_sentinel=0xFFFF),
    Generation("GEN-F", "41B, 64-bit masks, fnv1a_32 id (experiments, T8; private, run with --extra)",
               ">IHHQQQQB", id_fn=fnv1a_32),
]


# --------------------------------------------------------------------------
# Acceptance criteria (draft; see README.md for the full statements)
# --------------------------------------------------------------------------

CRITERIA = [
    ("C1", "round-trip exact: decode(encode(claim)) equals the claim, "
           "field for field, for every claim"),
    ("C2", "no silent loss: zero claims decode to changed content with no "
           "error raised (loud errors are recorded, not hidden)"),
    ("C3", "fits this repo's own vocabulary: no claim hits a capacity "
           "limit (mask width, rate/bounds index) while encoding"),
    ("C4", "room for the largest measurement pool in the ecosystem: a "
           "synthetic set with 142 distinct meas and 55 distinct rel "
           "entries round-trips without consolidation"),
    ("C5", "older generations decodable or flagged: the table/bin carries "
           "an explicit generation marker the decoder verifies, so a "
           "foreign record is never misread silently"),
    ("C6", "missing stays missing: a claim with an unstated cycle and "
           "empty lists round-trips as missing, not as a default value"),
    ("C7", "status has a slot or a stated rule: the decoded record or "
           "table carries a status field, or the schema states where "
           "status lives"),
]

# Ecosystem maximum vocabulary, measured in the WO-CLAIMGAP1 returns
# (geometric-to-binary: meas 142, rel 55). Used by C4.
LARGEST_MEAS = 142
LARGEST_REL = 55


def largest_pool_claims():
    meas = ["meas_pool_%03d" % i for i in range(LARGEST_MEAS)]
    rel = ["rel_pool_%03d" % i for i in range(LARGEST_REL)]
    return [{"id": "pool_probe", "rate": "dX/dt=pool_probe", "bounds": "synthetic,pool,none",
             "cond": [], "rel": rel, "fail": [], "meas": meas, "cyc": 0}]


def missing_cycle_claim():
    return {"id": "missing_probe", "rate": "dX/dt=missing_probe",
            "bounds": "synthetic,missing,none", "cond": [], "rel": [],
            "fail": [], "meas": [], "cyc": None}


def same_claim(a, b):
    """Field-for-field equality. cond/rel/fail/meas are bitmask sets in
    every shipped generation, so list order is not preserved by the binary
    layer; comparison is order-insensitive and this is stated in the
    README (the line layer is order-preserving and stays authoritative)."""
    keys = ("id", "rate", "bounds", "cond", "rel", "fail", "meas")
    for k in keys:
        av, bv = a[k], b[k]
        if isinstance(av, list) or isinstance(bv, list):
            if sorted(av) != sorted(bv):
                return False
        elif av != bv:
            return False
    if CYCLE_ENUM.get(a["cyc"], "unknown") != CYCLE_ENUM.get(b["cyc"], "unknown"):
        return False
    return True


def silent_diff(source, decoded):
    """True if decoded differs from source in a lossy way (dropped or
    changed values). Order-only differences are not losses."""
    for k in ("id", "rate", "bounds"):
        if source[k] != decoded[k]:
            return True
    for k in ("cond", "rel", "fail", "meas"):
        if sorted(source[k]) != sorted(decoded[k]):
            return True
    if CYCLE_ENUM.get(source["cyc"], "unknown") != CYCLE_ENUM.get(decoded["cyc"], "unknown"):
        return True
    return False


def trial_generation(gen, claims, table_claims=None):
    """Run one generation against one repo's claims.

    table_claims (default: claims) feeds table building in line order, so
    vocabulary indices can match the shipped CLAIM_TABLE.json even where a
    line is malformed (see parse_claims_file).

    Returns dict criterion -> (passed: bool, reason: str).
    """
    res = {}

    table = gen.build_table(table_claims if table_claims is not None else claims)
    roundtrip_ok, loud, silent = 0, 0, 0
    loud_msgs, silent_msgs = [], []
    for c in claims:
        try:
            blob = gen.encode(c, table)
            dec = gen.decode(blob, table)
        except Exception as e:  # loud failure: recorded, never hidden
            loud += 1
            if len(loud_msgs) < 3:
                loud_msgs.append("%s: %s: %s" % (c["id"], type(e).__name__, e))
            continue
        if same_claim(c, dec):
            roundtrip_ok += 1
        else:
            if silent_diff(c, dec):
                silent += 1
                if len(silent_msgs) < 3:
                    dropped = sorted(set(c["meas"]) - set(dec["meas"]))
                    silent_msgs.append("%s: decoded differs%s" % (
                        c["id"],
                        ("; e.g. meas lost %s" % dropped[:3]) if dropped else ""))
            else:
                roundtrip_ok += 1  # order-only difference

    n = len(claims)
    res["C1"] = (roundtrip_ok == n and n > 0,
                 "%d/%d round-trip exact" % (roundtrip_ok, n)
                 + ("; loud errors: " + "; ".join(loud_msgs) if loud else ""))
    res["C2"] = (silent == 0,
                 "silent changes: %d" % silent
                 + (("; e.g. " + "; ".join(silent_msgs)) if silent_msgs else ""))
    res["C3"] = (loud == 0,
                 "capacity errors: %d" % loud
                 + (("; e.g. " + "; ".join(loud_msgs)) if loud_msgs
                    else ("; mask width %d bits, vocab fits" % gen.mask_bits
                          if n else "; no claims")))

    # C4: largest pool
    pool = largest_pool_claims()
    try:
        pt = gen.build_table(pool)
        blob = gen.encode(pool[0], pt)
        dec = gen.decode(blob, pt)
        ok = same_claim(pool[0], dec)
        res["C4"] = (ok, "%d meas / %d rel round-trip %s"
                     % (LARGEST_MEAS, LARGEST_REL, "exact" if ok else "changed"))
    except Exception as e:
        res["C4"] = (False, "cannot encode %d-entry pool: %s: %s"
                     % (LARGEST_MEAS, type(e).__name__, e))

    # C5: generation marker verified on decode. No shipped generation
    # writes one; the functional check is whether a decoder handed a table
    # without a matching marker still decodes (it does, everywhere).
    marker = table.get("generation") or table.get("schema_generation")
    if marker is None:
        res["C5"] = (False, "no generation marker written or checked; "
                           "foreign records are misread or crash without a flag")
    else:
        res["C5"] = (True, "marker %r verified" % marker)

    # C6: missing cycle stays missing
    mc = missing_cycle_claim()
    try:
        mt = gen.build_table([mc])
        blob = gen.encode(mc, mt)
        dec = gen.decode(blob, mt)
        preserved = dec["cyc"] is None or dec["cyc"] == "unstated"
        res["C6"] = (preserved, "unstated cycle decodes as %r" % (dec["cyc"],))
    except Exception as e:
        res["C6"] = (False, "cannot encode a claim with an unstated "
                            "cycle: %s: %s" % (type(e).__name__, e))

    # C7: status slot or stated rule. Shipped generations have neither in
    # the record or the table.
    has_slot = "status" in gen.decode(
        gen.encode(claims[0], table), table) if claims else False
    has_rule = "status_rule" in table
    res["C7"] = (has_slot or has_rule,
                 "status slot in record: %s; rule in table: %s"
                 % (has_slot, has_rule))
    return res


# --------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------

def default_claim_sets():
    sets = []
    fx = os.path.join(HERE, "fixtures")
    for fname in sorted(os.listdir(fx)):
        if fname.endswith(".claims"):
            sets.append((fname[:-7], os.path.join(fx, fname)))
    # T10 proposed fills already live in this repo (dispatch returns)
    wo = os.path.join(REPO_ROOT, "dispatch", "returns",
                      "2026-12-10_claude_WO-CLAIMGAP1")
    for name in ("ai-sensor-index", "recovery-records"):
        p = os.path.join(wo, name + ".claims")
        if os.path.exists(p):
            sets.append(("acs-" + name + " (proposed fill)", p))
    return sets


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--extra", action="append", default=[],
                    metavar="NAME=PATH", help="additional claim set, "
                    "NAME=PATH (e.g. experiments=/clone/.claims)")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv)

    claim_sets = default_claim_sets()
    for e in args.extra:
        name, path = e.split("=", 1)
        claim_sets.append((name, path))

    width = max(len(g.gid) for g in GENERATIONS) + 2
    print("claim-codec generation trials (WO-CLAIMGAP1 follow-up)")
    print("criteria: " + "; ".join("%s %s" % (c, d.split(':')[0])
                                  for c, d in CRITERIA))
    print()

    tally = {g.gid: {c: [0, 0] for c, _ in CRITERIA} for g in GENERATIONS}
    for name, path in claim_sets:
        claims, lenient, ordered, malformed = parse_claims_file(path)
        print("repo %s: %d claim lines%s" % (
            name, len(claims),
            (", %d malformed: %s" % (len(malformed),
             "; ".join("line %d %s" % (l, r) for l, r in malformed)))
            if malformed else ""))
        for gen in GENERATIONS:
            if not claims:
                continue
            res = trial_generation(gen, claims, table_claims=ordered)
            cells, allpass = [], True
            for cid, _ in CRITERIA:
                ok, reason = res[cid]
                tally[gen.gid][cid][0 if ok else 1] += 1
                allpass = allpass and ok
                cells.append("%s %s" % (cid, "pass" if ok else "FAIL"))
            print("  %-*s %s" % (width, gen.gid, "  ".join(cells)))
            if args.verbose:
                for cid, _ in CRITERIA:
                    ok, reason = res[cid]
                    print("      %s %s: %s" % (cid, "pass" if ok else "FAIL", reason))
        print()

    print("totals (pass / fail across %d claim sets):" % len(claim_sets))
    for gen in GENERATIONS:
        cells = ["%s %d/%d" % (cid, tally[gen.gid][cid][0], sum(tally[gen.gid][cid]))
                 for cid, _ in CRITERIA]
        print("  %-*s %s" % (width, gen.gid, "  ".join(cells)))
    print()
    print("This harness records results only. It does not select a generation;")
    print("the choice is a separate decision against these criteria.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
