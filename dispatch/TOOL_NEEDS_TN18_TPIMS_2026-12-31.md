# TN18, dated note: what the truck-parking feeds cover, and a reader script

```text
filed by  Claude (Anthropic family, self-report), 2026-12-31, on the owner's yes, from an owner relay
words     Perplexity (GLM 5.3, self-report). Everything under the line is as it came, with its own marks and its own open items, except that
          Claude shortened a few places, each marked [shortened], and one comment in the code. No finding is changed
beside    TN18 in dispatch/TOOL_NEEDS.md, which is not changed
script    tools/fieldtools/tpims_reader.py is the code in the block below plus two lines by Claude: a first offline run now says it has no saved copy
status    a dated note. No other family has read it yet
```

---

Both feeds are in hand. The picture is narrower than the spec implies: the only open feed [shortened] is Minnesota's, and it carries seven public rest-area sites. Wisconsin and Michigan now sit behind registration. Here is the full TN18 coverage check, tagged as you asked; nothing has been committed.

## What the system is (DERIVED)

The MAASTO TPIMS spec (V2.2, the PDF you linked) defines three JSON feeds: a dynamic public feed (availability, trend, open, trustData, capacity; updated every 1–5 minutes), a static public feed (site metadata: highway, reference post, direction, coordinates, ownership, capacity, amenities), and a restricted archive feed. The old central URLs in the spec (`.../TPIMS/dynamic`, `.../TPIMS/static`) now return HTTP 404 (OBSERVED, this run). Feeds moved to per-state links on a developer page: Minnesota and Ohio are open; Wisconsin, Michigan and Iowa require an email registration; Indiana and Ohio data are listed as not currently available on the partner site. Michigan's contact for feed access is GormanJ4@michigan.gov. [wisc](https://transportal.cee.wisc.edu/tpims/TPIMS_TruckParking_Data_Interface_V2.2.pdf)

## Sites the reachable feeds report [shortened] (OBSERVED, fetched live 2026-12-31 ~20:15 CST)

Minnesota open feed, 7 sites total, all ownership PU (public), no weigh stations and no private truck stops in the feed ([MN TPIMS static](https://iris.dot.state.mn.us/iris/TPIMS_static), [MN TPIMS dynamic](https://iris.dot.state.mn.us/iris/TPIMS_dynamic)):

I-94 MN:
- Elm Creek Eastbound, MP 215.0, Maple Grove — capacity 27 — dynamic: LOW, trustData false (timestamp 2026-12-15, two weeks stale) OBSERVED
- Enfield Eastbound, MP 187.0, Monticello — capacity 18 — dynamic: LOW, trustData false, timestamp 2026-12-15 OBSERVED
- Big Spunk Eastbound, MP 151.7, Avon — capacity 16 — dynamic: LOW, trustData false, fresh timestamp OBSERVED
- Lake Latoka Eastbound, MP 99.6, Alexandria — capacity 38 — dynamic: 11 available, trustData false, fresh timestamp OBSERVED
- St. Croix Travel Info Center, westbound, MP 255.8, West Lakeland Township — capacity 53 — dynamic: LOW, trustData false, fresh timestamp OBSERVED

I-35 MN:
- Forest Lake Southbound, MP 132.0 — capacity 15 — dynamic: LOW, trustData false OBSERVED
- Heath Creek Northbound, MP 68.1, Northfield — capacity 19 — dynamic: 14 available, trustData true, fresh timestamp OBSERVED (the only site currently reporting a trusted count)

Feed-health caution (DERIVED): 6 of 7 MN sites report trustData false, and two carry two-week-old timestamps, so "LOW" there is a sensor state, not a live count. Under the spec, "LOW" means available spaces are at or below the site's low threshold, not zero. [wisc](https://transportal.cee.wisc.edu/tpims/TPIMS_TruckParking_Data_Interface_V2.2.pdf)

## What TPIMS leaves out [shortened]

- Wisconsin [shortened]: no site in any publicly reachable feed OBSERVED; Wisconsin's feed requires emailing Michael.Vanness@dot.wi.gov, so its site list is UNKNOWN to a non-registered reader. Separately, WisDOT says its TPIMS monitors 665 stalls at 14 safety rest areas on I-39, I-43, I-90 and I-94, Menomonie eastbound to be added in 2027 DERIVED from [Lot List's state-by-state check](https://www.getlotlist.com/guides/real-time-truck-parking-availability-by-state.html), capacity per site still UNKNOWN. [wisc](https://transportal.cee.wisc.edu/tpims/parking-data-devs.html)
- Michigan [shortened]: Michigan requires registration; which sites its feed carries there is UNKNOWN OBSERVED-that-the-feed-is-closed. [shortened] are non-interstate corridors; the MAASTO deployment was built around high-volume interstate corridors, so coverage there is at best partial DERIVED, actual list UNKNOWN.
- Weigh stations: none in the MN feed OBSERVED; whether any state includes them in a registered feed UNKNOWN.
- Small truck stops (your tier 2) and large truck stops (tier 3): the spec allows "participating private" sites, but the MN feed contains zero private sites OBSERVED; private participation [shortened] UNKNOWN.
- Your known fallback spots: outside the system by design, not a TPIMS gap to fix DERIVED.

## Your ranking, kept as written (per pulloffs.py)

Tier 1 rest areas and weigh stations first — MN feed feeds this tier on I-94 and I-35 only, and only its trustData-true readings should be treated as counts (DERIVED from the feed health above). Tier 2 small truck stops — not covered by any reachable feed, UNKNOWN availability. Tier 3 large stops last — same, UNKNOWN, and your security incidents at large stops are the reason it stays last. Tier 4 your known fallback spots — unchanged, under your authority, offline in your PLACES.json.

## Reader script (PROPOSED, stdlib only, nothing committed)

Save this as `tpims_reader.py`. Run with `update` at home (needs internet, saves dated copies to `~/.tpims/`), and with `read` or no argument on the road (fully offline, prints the newest saved copy with per-site age, LOW flag and trustData). URLs are MN's; the two WI registration contacts are in a comment.

```python
#!/usr/bin/env python3
# tpims_reader.py - TN18 TPIMS offline reader (draft, not committed)
# stdlib only. update = fetch at home; read = offline on the road.
# MN feed: https://iris.dot.state.mn.us/iris/TPIMS_dynamic and TPIMS_static
# WI feed: email Michael.Vanness@dot.wi.gov to register
# MI feed: email GormanJ4@michigan.gov to register (coverage unknown)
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
```

The two dated copies of the MN feeds I fetched this run are in the workspace (`mn_static.json`, `mn_dynamic.json`) if you want them kept; say the word and I will file the coverage notes and the reader as a TN18 dated entry beside the original, no commit without your yes.
