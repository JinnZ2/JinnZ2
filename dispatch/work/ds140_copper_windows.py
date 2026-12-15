#!/usr/bin/env python3
"""ds140_copper_windows.py -- read USGS Data Series 140 copper (xlsx) and print the two
K1 windows at source depth. Co-authored, CC0. Stdlib only, no network.

Status: PROPOSED. Tested only on a constructed xlsx (see --selftest). Not established:
that the DS 140 sheet layout matches what this reader expects; the script prints the
header row it found and every row it used, so a reader can check against the file.

Usage:
  python3 ds140_copper_windows.py ds140-2017-coppe.xlsx > ds140_copper_windows.txt
  python3 ds140_copper_windows.py --selftest

Windows: 1900-1950 and 2003-2023 (WO-K7-1). DS 140's 2017 update ends before 2023: years
past the last row are printed as VOID, never filled.

What it prints, per window: the header row as found; every row in the window, verbatim
(cell text as stored); for each column whose header names a unit value or production:
first year, last year, value at each, ratio last/first, and the years with no value.
No averages are taken across a missing year. Nothing is converted between dollar bases:
DS 140's own constant-dollar column is reported as DS 140 states it (its base year is in
its header); "real" dollars bridge the price level only, not the regime (physical_base
REGIME rule).
"""
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
WINDOWS = ((1900, 1950), (2003, 2023))
WANT = re.compile(r"unit\s*value|production", re.I)


def _col(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """Return {sheet name: [[cell text, ...], ...]} with cell text exactly as stored."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    target = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for sh in wb.find("m:sheets", NS):
        rid = sh.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
        part = "xl/" + target[rid].lstrip("/").replace("xl/", "", 1)
        rows = []
        for row in ET.fromstring(z.read(part)).iter(f"{{{NS['m']}}}row"):
            cells = {}
            for c in row.findall("m:c", NS):
                v = c.find("m:v", NS)
                if c.get("t") == "s" and v is not None:
                    txt = shared[int(v.text)]
                elif c.get("t") == "inlineStr":
                    txt = "".join(t.text or "" for t in c.iter(f"{{{NS['m']}}}t"))
                else:
                    txt = v.text if v is not None else ""
                cells[_col(c.get("r"))] = txt
            rows.append([cells.get(i, "") for i in range(max(cells) + 1)] if cells else [])
        out[sh.get("name")] = rows
    return out


def _year(cell):
    m = re.fullmatch(r"\s*(\d{4})(\.0)?\s*", cell or "")
    return int(m.group(1)) if m else None


def _num(cell):
    try:
        return float(cell)
    except (TypeError, ValueError):
        return None


def windows(rows):
    """Find the header row (first row with a 'Year' cell followed by year rows)."""
    hdr_i = next((i for i, r in enumerate(rows) if any(c.strip().lower() == "year" for c in r)),
                 None)
    if hdr_i is None:
        return None, "no header row with a 'Year' cell"
    hdr = rows[hdr_i]
    ycol = [c.strip().lower() for c in hdr].index("year")
    data = {}
    for r in rows[hdr_i + 1:]:
        y = _year(r[ycol]) if len(r) > ycol else None
        if y is not None:
            data[y] = r
    return (hdr_i, hdr, ycol, data), None


def report(path):
    raw = open(path, "rb").read()
    lines = [f"file: {path}", f"sha256: {hashlib.sha256(raw).hexdigest()}"]
    for name, rows in read_xlsx(path).items():
        lines += ["", f"## sheet {name!r}"]
        got, err = windows(rows)
        if err:
            lines.append(f"skipped: {err}")
            continue
        hdr_i, hdr, ycol, data = got
        # multi-row headers: show the rows above too, verbatim
        for i in range(max(0, hdr_i - 3), hdr_i + 1):
            lines.append(f"header row {i + 1}: {rows[i]}")
        cols = [j for j, h in enumerate(hdr) if WANT.search(h or "")]
        lines.append(f"columns read: {[(j, hdr[j]) for j in cols]}")
        for a, b in WINDOWS:
            lines += ["", f"### window {a}-{b}"]
            for y in range(a, b + 1):
                lines.append(f"{y}: {data[y]}" if y in data else f"{y}: VOID (no row)")
            for j in cols:
                pts = {y: _num(data[y][j]) if y in data and len(data[y]) > j else None
                       for y in range(a, b + 1)}
                have = [y for y, v in pts.items() if v is not None]
                miss = [y for y, v in pts.items() if v is None]
                if not have:
                    lines.append(f"[{hdr[j]}] no values in window: VOID")
                    continue
                y0, y1 = have[0], have[-1]
                ratio = pts[y1] / pts[y0] if pts[y0] else None
                lines.append(f"[{hdr[j]}] {y0}: {pts[y0]!r} -> {y1}: {pts[y1]!r}; "
                             f"last/first = {ratio!r} [R]; years without a value: "
                             f"{miss if miss else 'none'}")
    return "\n".join(lines)


def _selftest():
    import io
    import os
    import tempfile
    ss = ["Year", "Production", "Unit value ($/t)", "Unit value (98$/t)", "W"]
    sst = ('<sst xmlns="%s">' % NS["m"]) + "".join(f"<si><t>{s}</t></si>" for s in ss) + "</sst>"

    def c(ref, v, s=False):
        return f'<c r="{ref}" t="s"><v>{v}</v></c>' if s else f'<c r="{ref}"><v>{v}</v></c>'
    rows = ['<row r="1">' + "".join(c(f"{L}1", i, True) for i, L in enumerate("ABCD")) + "</row>"]
    for k, y in enumerate((1900, 1901, 1950, 2003, 2017), start=2):
        rows.append(f'<row r="{k}">' + c(f"A{k}", y) + c(f"B{k}", 100 + k)
                    + c(f"C{k}", 10 * k) + (c(f"D{k}", 4, True) if y == 1901 else c(f"D{k}", 5 * k))
                    + "</row>")
    sheet = f'<worksheet xmlns="{NS["m"]}"><sheetData>{"".join(rows)}</sheetData></worksheet>'
    wb = (f'<workbook xmlns="{NS["m"]}" xmlns:r="http://schemas.openxmlformats.org/'
          f'officeDocument/2006/relationships"><sheets><sheet name="Copper" sheetId="1" '
          f'r:id="rId1"/></sheets></workbook>')
    rel = ('<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
           '<Relationship Id="rId1" Target="worksheets/sheet1.xml" Type="x"/></Relationships>')
    fd, p = tempfile.mkstemp(suffix=".xlsx")
    os.close(fd)
    with zipfile.ZipFile(p, "w") as z:
        z.writestr("xl/sharedStrings.xml", sst)
        z.writestr("xl/workbook.xml", wb)
        z.writestr("xl/_rels/workbook.xml.rels", rel)
        z.writestr("xl/worksheets/sheet1.xml", sheet)
    out = report(p)
    os.remove(p)
    assert "1902: VOID (no row)" in out, out
    assert "[Unit value ($/t)] 1900: 20.0 -> 1950: 40.0; last/first = 2.0" in out, out
    assert "[Unit value (98$/t)]" in out and "years without a value: [1901," in out, out
    assert "2023: VOID (no row)" in out, out
    print("selftest OK (constructed xlsx; describes nothing)")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        _selftest()
    elif len(sys.argv) == 2:
        print(report(sys.argv[1]))
    else:
        sys.exit(__doc__)
