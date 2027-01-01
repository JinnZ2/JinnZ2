#!/usr/bin/env python3
# tpims_reader.py - TN18 TPIMS offline reader (draft, not committed)
# stdlib only. update = fetch at home; read = offline on the road.
# MN feed: https://iris.dot.state.mn.us/iris/TPIMS_dynamic and TPIMS_static
# WI feed: email Michael.Vanness@dot.wi.gov to register
# MI feed: email GormanJ4@michigan.gov to register (U.P. coverage unknown)
# Spec: TPIMS_TruckParking_Data_Interface_V2.2.pdf (transportal.cee.wisc.edu/tpims/)
import json, os, sys, urllib.request
from datetime import datetime, timezone

DYNAMIC = "https://iris.dot.state.mn.us/iris/TPIMS_dynamic"
STATIC  = "https://iris.dot.state.mn.us/iris/TPIMS_static"
HOME = os.path.join(os.path.expanduser("~"), ".tpims")

def update():
    os.makedirs(HOME, exist_ok=True)
    out = {}
    for label, url in (("dynamic", DYNAMIC), ("static", STATIC)):
        with urllib.request.urlopen(url, timeout=60) as r:
            data = json.load(r)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        path = os.path.join(HOME, "%s_%s.json" % (label, stamp))
        with open(path, "w") as f:
            json.dump(data, f, indent=1)
        out[label] = (path, data)
        print("saved %d sites -> %s" % (len(data), path))
    return out

def latest(prefix):
    if not os.path.isdir(HOME):  # first run, nothing saved yet
        return None, None
    files = sorted(f for f in os.listdir(HOME) if f.startswith(prefix))
    if not files:
        return None, None
    path = os.path.join(HOME, files[-1])
    return path, json.load(open(path))

def read():
    spath, static = latest("static_")
    dpath, dynamic = latest("dynamic_")
    if not static and not dynamic:
        print("no saved copy under %s ; run: python3 tpims_reader.py update" % HOME)
        return
    dyn = {d["siteId"]: d for d in dynamic} if dynamic else {}
    now = datetime.now(timezone.utc)
    print("static: %s" % (spath or "none"))
    print("dynamic: %s" % (dpath or "none"))
    for s in sorted(static or [], key=lambda x: (x.get("relevantHighway",""), float(x.get("referencePost") or 0))):
        sid = s["siteId"]
        loc = s.get("location") or {}
        line = "%s | %s MP %s | %s | %s, %s | cap %s" % (
            sid, s.get("relevantHighway"), s.get("referencePost"),
            s.get("directionOfTravel"), loc.get("city"), loc.get("state"),
            s.get("capacity"))
        d = dyn.get(sid)
        if d:
            try:
                ts = datetime.strptime(d["timeStamp"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                age_h = (now - ts).total_seconds() / 3600.0
            except Exception:
                age_h = None
            line += " | avail %s | open %s | trustData %s | age %s" % (
                d.get("reportedAvailable"), d.get("open"), d.get("trustData"),
                ("%.1fh" % age_h) if age_h is not None else "UNKNOWN")
        else:
            line += " | avail UNKNOWN (no dynamic record)"
        print(line)
        print("  name: %s" % s.get("name"))
    # dynamic-only sites (not in static)
    for sid, d in dyn.items():
        if not any(s["siteId"] == sid for s in static or []):
            print("%s | in dynamic only: %s" % (sid, d))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "read"
    if cmd == "update":
        update()
    else:
        read()
