#!/usr/bin/env python3
"""render_e8.py -- E8 picture arm for WO-X8: each numeric claim's point drawn on its source's own
series, values read from the ORIGINAL bytes (xlsx XML, PDF text), not from transcriptions.
Co-authored, CC0. Needs matplotlib (not stdlib; optional arm). Rerun: python3 render_e8.py K8_DIR OUT_DIR
Substrate of every image: this script's render of the named original (independence class
"render by the item author"): a runner can rerun it, or render its own.
"""
import sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

K8, OUT = Path(sys.argv[1]), Path(sys.argv[2])
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def ds140():
    z = zipfile.ZipFile(K8 / "ds140-2017-coppe.xlsx")
    ss = ["".join(t.text or "" for t in si.iter("{%s}t" % NS["m"]))
          for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS)]
    rows = {}
    for r in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter("{%s}row" % NS["m"]):
        vals = []
        for c in r.findall("m:c", NS):
            v = c.find("m:v", NS)
            x = v.text if v is not None else ""
            vals.append(ss[int(x)] if c.get("t") == "s" else x)
        if vals and vals[0].isdigit():
            rows[int(vals[0])] = vals
    return rows


def num(x):
    try:
        return float(x)
    except ValueError:
        return None


def plot(name, xs, ys, claim, title, ylabel, log=False):
    fig, ax = plt.subplots(figsize=(6, 3.6), dpi=110)
    ax.plot(xs, ys, color="#3b6ea8", marker="o", ms=3, label="source series (original bytes)")
    ax.scatter([claim[0]], [claim[1]], color="#c0392b", s=60, zorder=5, label="value the claim implies")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    if log:
        ax.set_yscale("log")
    ax.set_title(title.replace("$", r"\$"), fontsize=9)   # "$/t" is text, not math
    ax.set_ylabel(ylabel.replace("$", r"\$"), fontsize=8)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)


rows = ds140()
yr = list(range(2003, 2018))
plot("Y03", yr, [num(rows[y][1]) for y in yr], (2017, 1040000), "Y03: DS 140 primary production, 2003-2017", "t Cu")
yr = list(range(1900, 1951))
plot("Y05", yr, [num(rows[y][11]) for y in yr], (1950, 7000 / 2), "Y05: DS 140 unit value (98$/t), 1900-1950; point = half of 1900", "1998 $/t")
plot("Y06", yr, [num(rows[y][12]) for y in yr], (1950, 495000 * 48), "Y06: DS 140 world production, 1900-1950; point = 48 x 1900", "t Cu", log=True)
mine = {2019: 1260, 2020: 1200, 2021: 1230, 2022: 1230, 2023: 1100}   # MCS 2024 PDF p.1 table
plot("Y01", list(mine), list(mine.values()), (2023, 1230 * (1 - 0.11)), "Y01: MCS 2024 US mine production; point = 2022 less 11%", "thousand t")
comex = {2019: 272.3, 2020: 279.9, 2021: 424.3, 2022: 400.7, 2023: 390}  # cents/lb, MCS 2024 PDF p.1
plot("Y02", list(comex), [c / 100 * 2204.62 for c in comex.values()], (2023, 860), "Y02: COMEX price as $/t (cents/lb x 22.0462); point = claimed $/t", "$/t", log=True)
print("rendered Y01 Y02 Y03 Y05 Y06")
