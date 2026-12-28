#!/usr/bin/env python3
"""pilot.py -- run order_check and evidence on real filed material, not fixtures.
Co-authored, CC0. Stdlib only.

Usage: python3 tools/coldreader/pilot.py   (from the JinnZ2 repo root) > pilot_output.txt

Inputs (all in this repo): the WO-GR13 order as sent (pilot_inputs/), GPT's WO-GR13 return
and Kimi's WO-K10 return as text extracts (pilot_inputs/), the DS 140 xlsx and the PP 820
pages in dispatch/work/k8/, and Indus's eq51 probe identity as recorded in explorative-math.
The evidence store is built in a temporary directory and thrown away; nothing is written.
"""
import hashlib
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import evidence as ev  # noqa: E402
import order_check as oc  # noqa: E402

PI = HERE / "pilot_inputs"
K8 = ROOT / "dispatch" / "work" / "k8"


def show(title, v):
    print(f"\n## {title}")
    print("CONFORMS" if not v else "\n".join("  " + x for x in v))


def main():
    print("# cold-reader pilot on filed material")
    show("order WO-GR13 (as sent by Claude)", oc.check_order((PI / "WO-GR13_order.txt").read_text()))
    show("order WO-K10 (as sent by Claude)", oc.check_order((PI / "WO-K10_order.txt").read_text()))
    show("return WO-GR13 (GPT, text extract of the .docx)",
         oc.check_return((PI / "WO-GR13_return_gpt.txt").read_text(), addressee="GPT"))
    show("return WO-K10 (Kimi, from the relay file)",
         oc.check_return((PI / "WO-K10_return_kimi.txt").read_text(), addressee="Kimi"))

    with tempfile.TemporaryDirectory() as d:
        s = ev.Store(d)
        url = ("https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/"
               "s3fs-public/atoms/files/ds140-2017-coppe.xlsx")
        x = s.put((K8 / "ds140-2017-coppe.xlsx").read_bytes())
        for fam, runner in (("MOONSHOT", "Kimi"), ("OPENAI", "GPT")):
            s.add({"type": "ACQUIRE", "object": x, "requested": url, "observed": url,
                   "runner": runner, "family": fam, "date": "2026-12-06", "outcome": "OK"})
        print("\n## DS 140 copper xlsx")
        print("  byte:", s.byte_verdict(x), "| source:", s.source_verdict(x))

        pp = s.put((K8 / "USGS_PP820_pp165-166.pdf").read_bytes())
        full = "18e701b00efbf5870e96b65e770762ef0c4f02ef02bcf0dba36c580f9562f1e5"
        s.add({"type": "ACQUIRE", "object": full, "requested": "https://pubs.usgs.gov/pp/0820/report.pdf",
               "observed": "https://dggs.alaska.gov/webpubs/usgs/p/text/p0820.pdf", "runner": "GPT",
               "family": "OPENAI", "date": "2026-12-06", "outcome": "OK"})
        s.add({"type": "DERIVE", "inputs": [full], "output": pp, "activity": "extract printed pp. 165-166",
               "runner": "GPT", "family": "OPENAI"})
        print("\n## PP 820 pages 165-166")
        print("  byte:", s.byte_verdict(pp), "| source:", s.source_verdict(pp))
        print("  full PDF (acquired by GPT, not held here):", s.byte_verdict(full),
              "| source:", s.source_verdict(full))
        print("  lineage of the extract:", s.lineage(pp))

        # explorative-math C1 routes, as held there (return bytes copied in here by hash only)
        probe = PI / "indus_eq51_probe.py"
        if probe.exists():
            r = s.put(probe.read_bytes())
            s.add({"type": "RETURN", "return_id": "indus-WO-I2", "object": r, "work_order": "WO-I2",
                   "runner": "Indus", "family": "SARVAM", "addressee": "Indus", "relay": "owner"})
            s.add({"type": "ROUTE", "claim": "C1", "route_id": "C1/1", "return_id": "indus-WO-I2",
                   "family": "SARVAM", "work_order": "WO-I2"})
        s.add({"type": "ROUTE", "claim": "C1", "route_id": "C1/2", "return_id": "grok-WO-GR3",
               "family": "XAI", "work_order": "WO-GR3"})
        print("\n## explorative-math C1 routes")
        for k, val in s.route_verdicts("ANTHROPIC").items():
            print(f"  {k}: {val[0]} ({val[1]})")


if __name__ == "__main__":
    main()
