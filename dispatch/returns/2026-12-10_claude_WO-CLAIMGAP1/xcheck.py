"""WO-CLAIMGAP1 step 3 cross-check, Claude (Claude Opus 5.5), 2026-12-10.

Method: for each repo, read every non-empty, non-'#' line of its .claims file,
split on '|' (8 fields expected: id|rate|bounds|cond|rel|fail|meas|cyc),
check rate and bounds as whole strings and cond/rel/fail/meas items (comma-split)
against the same-named CLAIM_TABLE.json arrays ('rates' for rate). Then read the
.claims.bin in fixed records of the repo's own size, take the first 4 bytes (id
field, big-endian) and compare against the repo's own id function applied to the
line ids (array index for Regenerative-intelligence-core).
"""
import importlib.util, json, struct, sys, zlib
from pathlib import Path

ROOT = Path("/tmp/cg")


def load_mod(repo, name):
    p = ROOT / repo / name
    spec = importlib.util.spec_from_file_location(f"m_{repo.replace('-', '_')}", p)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(ROOT / repo))
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return m


def lines_of(path):
    out = []
    for raw in path.read_text().splitlines():
        s = raw.strip()
        if s and not s.startswith("#"):
            out.append(s)
    return out


def check(repo, claims_file, table_file="CLAIM_TABLE.json"):
    t = json.loads((ROOT / repo / table_file).read_text())
    ls = lines_of(ROOT / repo / claims_file)
    bad_fields = [(i, len(l.split("|")), l[:70]) for i, l in enumerate(ls) if len(l.split("|")) != 8]
    miss = {k: [] for k in ("rate", "bounds", "cond", "rel", "fail", "meas")}
    ids = []
    for l in ls:
        f = l.split("|")
        if len(f) != 8:
            continue
        cid, rate, bounds, cond, rel, fail, meas, cyc = f
        ids.append(cid)
        if rate not in t.get("rates", []):
            miss["rate"].append(cid)
        if bounds not in t.get("bounds", []):
            miss["bounds"].append(cid)
        for k, v in (("cond", cond), ("rel", rel), ("fail", fail), ("meas", meas)):
            for item in [x for x in v.split(",") if x]:
                if item not in t.get(k, []):
                    miss[k].append(f"{cid}:{item}")
    return t, ls, ids, bad_fields, miss


def bin_ids(repo, binfile, size):
    b = (ROOT / repo / binfile).read_bytes()
    n, rem = divmod(len(b), size)
    return [struct.unpack(">I", b[i * size:i * size + 4])[0] for i in range(n)], len(b), rem


def report(repo, claims_file, size=None, binfile=None, idfn=None, table_file="CLAIM_TABLE.json"):
    t, ls, ids, bad, miss = check(repo, claims_file, table_file)
    print(f"== {repo}/{claims_file}: {len(ls)} lines, {len(ids)} parse to 8 fields")
    for b in bad:
        print(f"   FIELD COUNT line {b[0]}: {b[1]} fields: {b[2]!r}")
    tot = sum(len(v) for v in miss.values())
    print(f"   values not in table: {tot}  " + " ".join(f"{k}={len(v)}" for k, v in miss.items()))
    for k, v in miss.items():
        if v:
            print(f"     {k}: {v[:4]}{' ...' if len(v) > 4 else ''}")
    if binfile:
        bids, nbytes, rem = bin_ids(repo, binfile, size)
        want = [idfn(i, ids) for i in range(len(ids))]
        print(f"   bin: {nbytes} bytes / {size} = {len(bids)} records, remainder {rem}; "
              f"id set equal: {set(bids) == set(want)}; order equal: {bids == want}")
    return t, ids


if __name__ == "__main__":
    g = load_mod("Geometric-to-Binary-Computational-Bridge", "CLAIM_SCHEMA.py")
    report("Geometric-to-Binary-Computational-Bridge", ".claims", g.BIN_CLAIM_BYTES, ".claims.bin",
           lambda i, ids: g._id_hash(ids[i]))
    j = load_mod("JinnZ2", "CLAIM_SCHEMA.py")
    report("JinnZ2", ".claims", j.CLAIM_BYTES, ".claims.bin", lambda i, ids: j.id_hash(ids[i]))
    e = load_mod("experiments", "CLAIM_SCHEMA.py")
    report("experiments", ".claims", e.CLAIM_BIN_SIZE, ".claims.bin", lambda i, ids: e.fnv1a_32(ids[i]))
    t, ids = report("Regenerative-intelligence-core", ".claims", 17, ".claims.bin",
                    lambda i, ids: i)
    print("   table ids == line ids:", t.get("ids") == ids)
    report("Mandala-Computing", "mandala.claims")
    report("earth-systems-physics", "cascade_engine.claims")
    report("geometric-to-binary", ".claims")
