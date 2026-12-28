#!/usr/bin/env python3
"""order_packet.py - TN23 interruption-safe order packet (JinnZ2 dispatch/TOOL_NEEDS.md; GPT WO-X25 TN-GPT5).
Python 3 stdlib only; no network; runs nothing from the order's text; phone-buildable.
written by: Claude (claude-opus-5-5) · TN23 build · 2026-12-14 · co-authored, CC0

Why: a run can be cut off (tokens, context limit, reception, a scheduled run whose conversation filled up). The next
run, by any model family, should resume from a written checkpoint, not from chat history: the bus is the memory.

What it does:
  init    read an order file; record order id, order fingerprint (sha256, as TN11), pinned heads, step ids and the
          order's "do not:" operations into a checkpoint (JSON, signed in its "_signature" field)
  mark    set one step's state with evidence: DONE | PARTIAL | BLOCKED | NOT_RUN | PENDING; hashes the outputs and
          inputs named; records who marked it (agent, operator, model, session). Every write is atomic (temp file +
          os.replace); the previous checkpoint is kept as <file>.prev
  resume  print the resume plan: pending steps ONLY (RETEST, PARTIAL, BLOCKED, NOT_RUN, PENDING); DONE steps are
          rechecked (order fingerprint, heads, output and input hashes) and listed once as CARRIED, never counted as
          this run's own result
  pack    one zip: the order, the checkpoint, the outputs recorded so far, RESUME.md (the plan), SHA256SUMS
  verify  a packet zip: TN11's member and hash checks (return_check.check), then the checkpoint against the order and
          outputs inside the zip

States are mechanical. DONE needs evidence text; a file's presence is never DONE. PARTIAL is never success.
BLOCKED keeps the attempt, who holds the data, and the next allowed fallback: no blind retry.
It checks FORM and HASHES, not truth: a DONE here says a runner recorded evidence, not that the evidence holds.

usage:
  python3 order_packet.py init ORDER.md [--order-id WO-X] [--head NAME=SHA] [--ids S,T] [--step ID=text]
                               [--out CP.json] --agent A --model M [--operator O] [--session S]
  python3 order_packet.py mark CP.json STEP --state DONE --evidence "..." [--output PATH] [--input PATH]
                               [--exit N] [--op push] [--allowed-by "quote"] [--attempt ...] [--holder ...]
                               [--fallback ...] [--root DIR] --agent A --model M
  python3 order_packet.py resume CP.json [--order ORDER.md] [--head NAME=SHA] [--repo NAME=PATH] [--root DIR]
  python3 order_packet.py pack CP.json --order ORDER.md --out PACKET.zip [--root DIR] --agent A --model M
  python3 order_packet.py verify PACKET.zip
exit: 0 ok; 1 problems (refused write, changed order, damaged packet, gaps); 2 usage error
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import return_check as rc  # noqa: E402  TN11: path safety, SHA256SUMS and signature checks reused

SCHEMA = "TN23-CHECKPOINT/0.1"
STATES = ("PENDING", "DONE", "PARTIAL", "BLOCKED", "NOT_RUN", "RETEST")
ORDER_ID = re.compile(r"^WO-[A-Z0-9-]+$", re.I)
SHA = re.compile(r"\b[0-9a-f]{7,40}\b")
FIELD = re.compile(r"^[a-z][a-z ]{1,20}:\s")          # an order field at column 0 ("need:", "do not:")
STEP_LINE = re.compile(r"^(?:step\s+)?([A-Z]{1,2}\d{1,3}[a-z]?|\d{1,3})(?:[.):]\s*|\s+)(\S.*)$", re.I)
WRITE_OPS = ("push", "commit", "post", "merge", "pr")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def _same_sha(a, b):
    """TN11's rule: one is a prefix of the other, both at least 7 hex."""
    a, b = (a or "").lower(), (b or "").lower()
    return len(a) >= 7 and len(b) >= 7 and (a.startswith(b) or b.startswith(a))


def _who(a):
    return {"agent": a.agent or "UNKNOWN", "model": a.model or "unknown",
            "operator": getattr(a, "operator", None) or "UNKNOWN", "session": getattr(a, "session", None) or "none"}


def _sig(who, order_id):
    return f"written by: {who['agent']} ({who['model']}) · {order_id} · {_now()[:10]}"


# ---------------------------------------------------------------- order parsing

def parse_order(text, ids=None, order_id=None):
    """Order id, pinned heads, steps (id, text) and the do-not line, from an order in WORK_ORDER_FORMAT shape.
    Steps are read after the 'steps:' field up to the next field; with ids=("S","T") every line whose id starts with
    one of those prefixes is a step, anywhere in the file. No step found -> []: the caller refuses (NO_STEPS)."""
    lines = text.splitlines()
    if not order_id:
        sig = re.search(r"written by:[^\n]*?·\s*(WO-[A-Z0-9-]+)\s*·", text, re.I)
        order_id = sig.group(1) if sig else None
        for ln in lines:
            m = re.match(r"^\s*order:\s*(WO-[A-Z0-9-]+)", ln, re.I)
            if m:
                order_id = m.group(1)
                break
    heads, in_heads = {}, False
    for ln in lines:
        if re.match(r"^heads?:", ln, re.I):
            in_heads = True
            ln = ln.split(":", 1)[1]
        elif in_heads and (FIELD.match(ln) or not ln.startswith(" ")):
            in_heads = False
        if in_heads:
            for m in re.finditer(r"([A-Za-z0-9_./-]+)\s+([0-9a-f]{40})\b", ln):
                heads[m.group(1).split("/")[-1]] = m.group(2)
    do_not = []
    for i, ln in enumerate(lines):
        if re.match(r"^do not:", ln, re.I):
            do_not.append(ln.split(":", 1)[1].strip())
            for nxt in lines[i + 1:]:
                if not nxt.startswith(" ") or not nxt.strip():
                    break
                do_not.append(nxt.strip())
            break
    do_not = " ".join(do_not)
    steps, seen, dups = [], set(), []
    prefixes = tuple(p.strip().upper() for p in ids) if ids else None
    in_steps = False
    for ln in lines:
        if prefixes is None:
            if re.match(r"^steps?:", ln, re.I):
                in_steps = True
                continue
            if in_steps and FIELD.match(ln) and not STEP_LINE.match(ln):
                in_steps = False
            if not in_steps:
                continue
        m = STEP_LINE.match(ln)
        if not m:
            continue
        sid = m.group(1).upper()
        if prefixes is not None and not any(sid.startswith(p) and sid[len(p):][:1].isdigit() for p in prefixes):
            continue
        if sid in seen:
            dups.append(sid)
            continue
        seen.add(sid)
        steps.append({"id": sid, "text": m.group(2).strip()[:200]})
    forbidden = [op for op in WRITE_OPS if re.search(r"\b" + op + r"\b", do_not, re.I)]
    return {"order_id": order_id, "heads": heads, "steps": steps, "duplicate_ids": dups,
            "do_not": do_not, "forbidden_ops": forbidden}


# ---------------------------------------------------------------- checkpoint read / write

def save(path, cp, who):
    """Atomic: the old file goes to <path>.prev, the new one is written to a temp file and moved into place."""
    cp["_signature"] = _sig(who, cp["order_id"])
    cp["updated"] = _now()
    d = os.path.dirname(os.path.abspath(path))
    if os.path.exists(path):
        shutil.copy2(path, path + ".prev")
    fd, tmp = tempfile.mkstemp(prefix=os.path.basename(path) + ".", suffix=".tmp", dir=d)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        body = {"_signature": cp["_signature"], **{k: v for k, v in cp.items() if k != "_signature"}}
        json.dump(body, f, indent=1, ensure_ascii=False)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def _read(path):
    with open(path, encoding="utf-8") as f:
        cp = json.load(f)
    if cp.get("schema") != SCHEMA or not isinstance(cp.get("steps"), list):
        raise ValueError("not a " + SCHEMA + " file")
    return cp


def load(path):
    """Returns (checkpoint, notes). A damaged file falls back to <path>.prev and says so; nothing is guessed."""
    notes = []
    d, base = os.path.dirname(os.path.abspath(path)), os.path.basename(path)
    if any(n.startswith(base + ".") and n.endswith(".tmp") for n in os.listdir(d)):
        notes.append("INTERRUPTED_WRITE_FOUND: a temp file from an unfinished write is beside the checkpoint; "
                     "the checkpoint itself is the last complete write")
    try:
        return _read(path), notes
    except (OSError, ValueError) as e:
        if os.path.exists(path + ".prev"):
            try:
                cp = _read(path + ".prev")
                notes.append(f"CHECKPOINT_DAMAGED_USED_PREV ({e.__class__.__name__}): read {base}.prev; "
                             "the last mark may be lost, recheck the step it named")
                return cp, notes
            except (OSError, ValueError):
                pass
        raise SystemExit(f"CHECKPOINT_UNREADABLE {path}: {e}")


def _step(cp, sid):
    for s in cp["steps"]:
        if s["id"].upper() == sid.upper():
            return s
    return None


def _files(paths, root):
    out = []
    for p in paths or []:
        full = os.path.join(root, p) if root and not os.path.isabs(p) else p
        if not os.path.isfile(full):
            raise FileNotFoundError(p)
        out.append({"path": p, "sha256": _sha_file(full), "bytes": os.path.getsize(full)})
    return out


# ---------------------------------------------------------------- commands

def init(order_path, who, order_id=None, heads=None, ids=None, extra_steps=None):
    text = open(order_path, encoding="utf-8", errors="replace").read()
    p = parse_order(text, ids=ids, order_id=order_id)
    problems = []
    if not p["order_id"] or not ORDER_ID.match(p["order_id"]):
        problems.append(f"BAD_ORDER_ID {p['order_id']!r}: give --order-id WO-...")
    steps = p["steps"] + [{"id": i.upper(), "text": t} for i, t in (extra_steps or [])
                          if i.upper() not in {s["id"] for s in p["steps"]}]
    if not steps:
        problems.append("NO_STEPS: no 'steps:' block found; name them with --ids PREFIXES or --step ID=text")
    for d in p["duplicate_ids"]:
        problems.append(f"DUPLICATE_STEP_ID {d}: the first one kept; fix the order or name steps with --step")
    pinned = dict(p["heads"])
    pinned.update(heads or {})
    cp = {"schema": SCHEMA, "order_id": p["order_id"], "order_file": os.path.basename(order_path),
          "order_sha256": _sha_file(order_path), "heads": pinned, "do_not": p["do_not"],
          "forbidden_ops": p["forbidden_ops"], "created": _now(), "agents": [who],
          "steps": [{"id": s["id"], "text": s["text"], "state": "PENDING"} for s in steps],
          "log": [{"at": _now(), "by": who, "action": "init", "steps": len(steps)}]}
    if not pinned:
        problems.append("NO_HEADS: the order pins no head; resume cannot tell a moved repo (give --head NAME=SHA)")
    return cp, problems


def mark(cp, sid, state, who, evidence="", outputs=None, inputs=None, exit_code=None, ops=None, allowed_by="",
         attempt="", holder="", fallback="", root=None):
    """Returns a list of problems; an empty list means the mark was applied to cp."""
    state = state.upper()
    s = _step(cp, sid)
    if s is None:
        return [f"UNKNOWN_STEP {sid}: not in this checkpoint ({', '.join(x['id'] for x in cp['steps'])})"]
    if state not in STATES or state == "RETEST":
        return [f"BAD_STATE {state}: one of DONE PARTIAL BLOCKED NOT_RUN PENDING (RETEST is set by resume)"]
    forbidden = [o for o in (ops or []) if o.lower() in cp.get("forbidden_ops", [])]
    if forbidden and not allowed_by.strip():
        return [f"FORBIDDEN_OP {', '.join(forbidden)}: the order says 'do not: {cp.get('do_not', '')}'; "
                "quote the order's own exception with --allowed-by, or do not do it"]
    if state == "DONE" and not evidence.strip():
        return ["NO_EVIDENCE: DONE needs --evidence (what was found, with output hash, exit code or source); "
                "a file being present is not DONE"]
    if state == "BLOCKED" and not attempt.strip():
        return ["NO_ATTEMPT: BLOCKED records the attempt that was refused (--attempt), e.g. 'HTTP 403 at <host>'"]
    try:
        outs, ins = _files(outputs, root), _files(inputs, root)
    except FileNotFoundError as e:
        return [f"MISSING_FILE {e}: no pretend output; mark PARTIAL or NOT_RUN instead"]
    rec = {"id": s["id"], "text": s["text"], "state": state, "at": _now(), "by": who}
    if evidence:
        rec["evidence"] = evidence
    if outs:
        rec["outputs"] = outs
    if ins:
        rec["inputs"] = ins
    if exit_code is not None:
        rec["exit"] = exit_code
    if ops:
        rec["ops"] = ops
        if allowed_by:
            rec["allowed_by"] = allowed_by
    if state == "BLOCKED":
        rec["blocked"] = {"attempt": attempt, "holder": holder or "UNKNOWN", "fallback": fallback or "NONE"}
    s.clear()
    s.update(rec)
    if who not in cp["agents"]:
        cp["agents"].append(who)
    cp["log"].append({"at": rec["at"], "by": who, "action": "mark", "step": s["id"], "state": state})
    return []


def git_head(path):
    """HEAD sha of a clone, read from the .git files (no git binary needed). None if it cannot be read."""
    g = os.path.join(path, ".git")
    try:
        if os.path.isfile(g):
            g = os.path.join(path, open(g).read().split(":", 1)[1].strip())
        head = open(os.path.join(g, "HEAD")).read().strip()
        if not head.startswith("ref:"):
            return head
        ref = head.split(":", 1)[1].strip()
        if os.path.isfile(os.path.join(g, ref)):
            return open(os.path.join(g, ref)).read().strip()
        for ln in open(os.path.join(g, "packed-refs")):
            if ln.strip().endswith(" " + ref):
                return ln.split()[0]
    except (OSError, IndexError):
        return None
    return None


def plan(cp, order_path=None, heads_now=None, root=None):
    """Recheck the checkpoint and return {'state', 'problems', 'notes', 'pending', 'carried'}."""
    problems, notes = [], []
    retest_all = None
    if order_path:
        if _sha_file(order_path) != cp["order_sha256"]:
            problems.append("ORDER_CHANGED: the order file is not the one this checkpoint was made from "
                            f"(sha256 {cp['order_sha256'][:12]}...); read the new order before resuming")
            retest_all = "order changed since the checkpoint"
    else:
        notes.append("ORDER_NOT_CHECKED: no --order given; the order fingerprint was not compared")
    for name, now in (heads_now or {}).items():
        pin = cp["heads"].get(name)
        if not pin:
            notes.append(f"HEAD_NOT_PINNED {name}: the checkpoint pins no head for it")
        elif not now:
            notes.append(f"HEAD_UNREADABLE {name}")
        elif len(now) < 7:
            notes.append(f"HEAD_TOO_SHORT {name}={now}: under 7 hex, not compared (TN11 rule)")
        elif not _same_sha(pin, now):
            problems.append(f"HEAD_MOVED {name}: pinned {pin[:12]}, checked out {now[:12]}; check out the pinned "
                            "SHA (the order tests the pin), or every DONE step is RETEST")
            retest_all = retest_all or f"{name} head moved"
    pending, carried = [], []
    for s in cp["steps"]:
        st, why = s["state"], []
        if st == "DONE":
            if retest_all:
                why.append(retest_all)
            for kind in ("outputs", "inputs"):
                for f in s.get(kind, []):
                    if root is None:
                        continue
                    full = f["path"] if os.path.isabs(f["path"]) else os.path.join(root, f["path"])
                    if not os.path.isfile(full):
                        why.append(f"{kind[:-1]} missing: {f['path']}")
                    elif _sha_file(full) != f["sha256"]:
                        why.append(f"{kind[:-1]} changed since marked: {f['path']}")
            if why:
                pending.append({**s, "state": "RETEST", "why": "; ".join(why)})
            else:
                carried.append(s)
        else:
            pending.append(s)
    if root is None and any(s.get("outputs") or s.get("inputs") for s in cp["steps"]):
        notes.append("FILES_NOT_CHECKED: no --root given; recorded output and input hashes were not rechecked")
    order = {"RETEST": 0, "PARTIAL": 1, "BLOCKED": 2, "NOT_RUN": 3, "PENDING": 4}
    pending.sort(key=lambda s: order.get(s["state"], 9))
    state = "DONE_ALL" if not pending and not problems else ("STOP" if any(
        p.startswith("ORDER_CHANGED") for p in problems) else "RESUME")
    return {"state": state, "problems": problems, "notes": notes, "pending": pending, "carried": carried}


def render(cp, p, who=None):
    out = []
    if who:
        out.append(_sig(who, cp["order_id"]))
        out.append("")
    out.append(f"RESUME PLAN {cp['order_id']}  state {p['state']}  (form and hashes only; not a finding)")
    out.append(f"  order sha256: {cp['order_sha256']}   checkpoint updated {cp.get('updated', cp['created'])}")
    out.append("  heads pinned: " + (", ".join(f"{k} {v}" for k, v in cp["heads"].items()) or "NONE"))
    out.append("  written by: " + "; ".join(f"{a['agent']} ({a['model']}, {a['operator']})" for a in cp["agents"]))
    if cp.get("forbidden_ops"):
        out.append(f"  read-only for: {', '.join(cp['forbidden_ops'])} (order: do not: {cp['do_not']})")
    for x in p["problems"]:
        out.append(f"  PROBLEM {x}")
    for x in p["notes"]:
        out.append(f"  note    {x}")
    out.append(f"PENDING ONLY ({len(p['pending'])}):")
    for s in p["pending"]:
        line = f"  {s['id']:<6} {s['state']:<8} {s['text'][:90]}"
        if s["state"] == "RETEST":
            line += f"\n         why: {s['why']}"
        if s["state"] == "PARTIAL":
            line += "\n         partial output is not success: resume from it, then mark DONE with evidence"
            for f in s.get("outputs", []):
                line += f"\n         partial: {f['path']} sha256 {f['sha256'][:12]}"
        if s["state"] == "BLOCKED":
            b = s.get("blocked", {})
            line += (f"\n         attempt: {b.get('attempt')} · holder: {b.get('holder')} · fallback: {b.get('fallback')}"
                     "\n         no blind retry: take the fallback, or return NEED-MISSING with the attempt")
        out.append(line)
    if p["carried"]:
        by = sorted({f"{s['by']['agent']} ({s['by']['model']})" for s in p["carried"]})
        out.append(f"CARRIED ({len(p['carried'])} DONE by {', '.join(by)}): "
                   + " ".join(s["id"] for s in p["carried"]))
        out.append("  carried results are an earlier run's record: report them as CARRIED with who marked them; "
                   "they are not this run's independent result")
    out.append("RETURN without the owner copy-pasting: commit the checkpoint to the bus by PR "
               f"(dispatch/work/{cp['order_id']}/checkpoint.json, provenance lines Agent/Model/Session/Based-on), "
               "or send one zip: order_packet.py pack")
    return "\n".join(out) + "\n"


def pack(cp, order_path, out_zip, who, root=None):
    problems = []
    root = root or "."
    if _sha_file(order_path) != cp["order_sha256"]:
        problems.append("ORDER_CHANGED: the order given is not the one the checkpoint was made from")
    p = plan(cp, order_path, root=root)
    members = {}
    members["order/" + os.path.basename(order_path)] = open(order_path, "rb").read()
    files = {}
    for s in cp["steps"]:
        if s["state"] in ("DONE", "PARTIAL"):
            for f in s.get("outputs", []):
                rel = f["path"].replace("\\", "/")
                if not rc._safe(rel):
                    problems.append(f"UNSAFE_PATH {rel}: not packed")
                    continue
                full = os.path.join(root, f["path"])
                if not os.path.isfile(full):
                    problems.append(f"MISSING_OUTPUT {rel} (step {s['id']}): listed as RETEST in RESUME.md")
                    continue
                files["outputs/" + rel] = open(full, "rb").read()
    members.update(files)
    save_dir = tempfile.mkdtemp()
    cpf = os.path.join(save_dir, "checkpoint.json")
    save(cpf, cp, who)
    members["checkpoint.json"] = open(cpf, "rb").read()
    shutil.rmtree(save_dir, ignore_errors=True)
    members["RESUME.md"] = render(cp, p, who).encode("utf-8")
    sums = [f"{hashlib.sha256(b).hexdigest()}  {n}" for n, b in members.items()]
    sums.append(_sig(who, cp["order_id"]))
    tmp = out_zip + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in members.items():
            z.writestr(n, b)
        z.writestr("SHA256SUMS", "\n".join(sums) + "\n")
    os.replace(tmp, out_zip)
    return {"state": "PACKED" if not problems else "PACKED_WITH_GAPS", "problems": problems,
            "members": len(members) + 1, "plan": p["state"]}


def verify(zip_path):
    problems, notes = [], []
    cp = None
    with zipfile.ZipFile(zip_path) as z:
        names = set(z.namelist())
        if "checkpoint.json" not in names:
            problems.append("NO_CHECKPOINT")
        else:
            try:
                cp = json.loads(z.read("checkpoint.json").decode("utf-8"))
                if cp.get("schema") != SCHEMA:
                    problems.append("CHECKPOINT_SCHEMA " + str(cp.get("schema")))
            except ValueError as e:
                problems.append(f"CHECKPOINT_UNREADABLE {e}")
                cp = None
        r = rc.check(zip_path, (cp or {}).get("order_id") or "WO-NONE")
        if cp:
            orders = [n for n in names if n.startswith("order/") and not n.endswith("/")]
            if not orders:
                problems.append("NO_ORDER")
            for n in orders:
                if hashlib.sha256(z.read(n)).hexdigest() != cp.get("order_sha256"):
                    problems.append(f"ORDER_MISMATCH {n}: not the order the checkpoint was made from")
            if "RESUME.md" not in names:
                problems.append("NO_RESUME_MD")
            for s in cp.get("steps", []):
                for f in s.get("outputs", []) if s.get("state") in ("DONE", "PARTIAL") else []:
                    m = "outputs/" + f["path"].replace("\\", "/")
                    if m not in names:
                        (problems if s["state"] == "DONE" else notes).append(
                            f"OUTPUT_MISSING {m} (step {s['id']} {s['state']})")
                    elif hashlib.sha256(z.read(m)).hexdigest() != f["sha256"]:
                        problems.append(f"OUTPUT_CHANGED {m} (step {s['id']}): bytes differ from the checkpoint")
    for x in r["problems"]:
        kind = x.split()[0]
        if kind in ("NO_RETURN_MD", "MIXED_SIGNERS"):     # a packet is a run in progress, not a return
            notes.append("TN11 " + x)
        else:
            problems.append("TN11 " + x)
    notes += ["TN11 " + n for n in r["notes"]]
    return {"state": "PACKET_OK" if not problems else "PROBLEMS", "problems": problems, "notes": notes,
            "order_id": cp.get("order_id") if cp else None, "runners": r["runners"],
            "scope": "form and hashes only; says nothing about whether the content is true"}


# ---------------------------------------------------------------- command line

def _kv(items, ap, flag):
    out = {}
    for it in items:
        if "=" not in it:
            ap.error(f"{flag} takes NAME=VALUE")
        k, v = it.split("=", 1)
        out[k.split("/")[-1]] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    def who_args(p):
        p.add_argument("--agent", required=True)
        p.add_argument("--model", required=True, help="the model as you state it; 'unknown' if you cannot")
        p.add_argument("--operator")
        p.add_argument("--session")

    p = sub.add_parser("init")
    p.add_argument("order")
    p.add_argument("--order-id")
    p.add_argument("--head", action="append", default=[])
    p.add_argument("--ids", help="comma-separated step id prefixes to read anywhere in the order, e.g. S,T")
    p.add_argument("--step", action="append", default=[], help="ID=text, for steps the order does not list")
    p.add_argument("--out")
    who_args(p)
    p = sub.add_parser("mark")
    p.add_argument("checkpoint")
    p.add_argument("step")
    p.add_argument("--state", required=True)
    p.add_argument("--evidence", default="")
    p.add_argument("--output", action="append", default=[])
    p.add_argument("--input", action="append", default=[])
    p.add_argument("--exit", type=int)
    p.add_argument("--op", action="append", default=[])
    p.add_argument("--allowed-by", default="")
    p.add_argument("--attempt", default="")
    p.add_argument("--holder", default="")
    p.add_argument("--fallback", default="")
    p.add_argument("--root")
    who_args(p)
    p = sub.add_parser("resume")
    p.add_argument("checkpoint")
    p.add_argument("--order")
    p.add_argument("--head", action="append", default=[])
    p.add_argument("--repo", action="append", default=[], help="NAME=PATH of a clone; its HEAD is read")
    p.add_argument("--root")
    p = sub.add_parser("pack")
    p.add_argument("checkpoint")
    p.add_argument("--order", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--root")
    who_args(p)
    p = sub.add_parser("verify")
    p.add_argument("zip")
    a = ap.parse_args(argv)

    if a.cmd == "init":
        steps = []
        for s in a.step:
            if "=" not in s:
                ap.error("--step takes ID=text")
            steps.append(tuple(s.split("=", 1)))
        who = _who(a)
        cp, problems = init(a.order, who, a.order_id, _kv(a.head, ap, "--head"),
                            a.ids.split(",") if a.ids else None, steps)
        hard = [x for x in problems if x.startswith(("BAD_ORDER_ID", "NO_STEPS"))]
        for x in problems:
            print(("REFUSED " if x in hard else "note    ") + x)
        if hard:
            return 1
        out = a.out or f"{cp['order_id']}.checkpoint.json"
        save(out, cp, who)
        print(f"CHECKPOINT {out}: {cp['order_id']}, {len(cp['steps'])} steps PENDING, heads "
              + (", ".join(f"{k} {v[:12]}" for k, v in cp["heads"].items()) or "NONE"))
        return 0
    if a.cmd == "mark":
        cp, notes = load(a.checkpoint)
        for n in notes:
            print("note    " + n)
        who = _who(a)
        problems = mark(cp, a.step, a.state, who, a.evidence, a.output, a.input, a.exit, a.op, a.allowed_by,
                        a.attempt, a.holder, a.fallback, a.root)
        if problems:
            for x in problems:
                print("REFUSED " + x)
            return 1
        save(a.checkpoint, cp, who)
        print(f"MARKED {a.step.upper()} {a.state.upper()} in {a.checkpoint}")
        return 0
    if a.cmd == "resume":
        cp, notes = load(a.checkpoint)
        heads = _kv(a.head, ap, "--head")
        for name, path in _kv(a.repo, ap, "--repo").items():
            heads[name] = git_head(path)
        p = plan(cp, a.order, heads, a.root)
        p["notes"] = notes + p["notes"]
        sys.stdout.write(render(cp, p))
        return 1 if p["problems"] else 0
    if a.cmd == "pack":
        cp, notes = load(a.checkpoint)
        r = pack(cp, a.order, a.out, _who(a), a.root)
        print(f"{r['state']}  {a.out}  ({r['members']} members; plan {r['plan']})")
        for x in notes + r["problems"]:
            print("  " + x)
        return 0 if r["state"] == "PACKED" else 1
    if a.cmd == "verify":
        r = verify(a.zip)
        print(f"{r['state']}  {a.zip}  ({r['order_id']}; {r['scope']})")
        print(f"  runners signed: {', '.join(r['runners']) or 'NONE'}")
        for x in r["problems"]:
            print(f"  PROBLEM {x}")
        for x in r["notes"]:
            print(f"  note    {x}")
        return 0 if not r["problems"] else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
