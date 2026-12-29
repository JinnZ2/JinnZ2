"""Optional output stage: the scanner's scene record -> fixed-width bitstring in the conventions of the
Geometric-to-Binary-Computational-Bridge (JinnZ2), and back.

written by: Claude (Anthropic family) · fieldreason vision sequence, optional bridge output · 2026-12-19 · co-authored, CC0

Owner, voice 2026-12-19 15:46 UTC: "Let's set that up as an option on there." (after: could the vision aspects be made
"computer readable to you" "by using the computer architecture that we have in geometry to binary").

WHAT IS TAKEN FROM THE BRIDGE REPO (read at commit d77b73e76ed4)
  bridges/abstract_encoder.py  BinaryBridgeEncoder shape: modality, bit_depth, from_geometry(), to_binary(),
                               checksum() = sha256 of the bitstring, report()
  bridges/common.py            gray_code, bits_from_int, band_index, gray_bits (copied below unchanged in behavior:
                               this repo is stdlib and does not import that one; duplicates across repos are kept on
                               purpose there, READ_ME_THIS_WAY.md §1)
  bridges/pressure_encoder.py  field pattern [flag 1b][magnitude 3b Gray over 8 bands]
  GEIS/gies_codec.py           fixed-width records so a stream concatenates and parses (GIES-8)
  CLAUDE.md                    "Gray codes for all continuous-to-binary conversion"; "lossless round-trips"
NOT TAKEN
  GIES tokens (vertex|operator|symbol, octahedral states O/I/X/D): no reading of a gate's parts onto those states
  exists in either repo; forcing one would be a coinage. Not encodable atm.

WHAT IS LOSSLESS AND WHAT IS NOT
  Lossless: kind, which fields are VOID, signs, bands, connections, part order. decode(encode(x)) re-encodes to
  the same bits exactly.
  Banded (by the bridge's own design): a value comes back as its band [low, high), not the number. The plain
  scene record beside this keeps the numbers; this output never replaces it.

BAND EDGES: PROPOSED for a gate-sized scene, not calibrated. Change them here and the layout stays the same.
"""
import hashlib
import json
from typing import Dict, List, Optional

import numeric as nu
import shapes as sh

VOID = "VOID"
MODALITY = "scene_structure"     # plain description of the input; PROPOSED label
ENCODING_VERSION = "0.1"

# --- copied from bridges/common.py (Geometric-to-Binary-Computational-Bridge @ d77b73e) -----------------
def gray_code(n: int) -> int:
    return n ^ (n >> 1)


def bits_from_int(n: int, width: int) -> str:
    return format(n, f"0{width}b")


def band_index(value: float, bands: list) -> int:
    band = 0
    for i in range(len(bands) - 1, -1, -1):
        if value >= bands[i]:
            band = i
            break
    return band


def gray_bits(value: float, bands: list, n_bits: int = 3) -> str:
    return format(gray_code(band_index(value, bands)), f"0{n_bits}b")
# --- end copy ----------------------------------------------------------------------------------------------


def gray_decode(g: int) -> int:
    """Inverse of gray_code (not in bridges/common.py; needed for the decode direction)."""
    n = 0
    while g:
        n ^= g
        g >>= 1
    return n


# kind table: index 0 is VOID so an unknown kind is carried, not guessed. Kinds = scene_scan.LOADS keys.
KINDS = [VOID, "gate_leaf", "post", "hinge", "clasp", "soil"]          # 3 bits -> up to 8
PART_BITS = 4                                                        # up to 15 parts, 15 links per scene

# field: (name, scene variable, signed, unit, bands)  — bands PROPOSED, 8 lower edges each
FIELDS = [
    ("lean", "lean from true vertical", True, "deg", [0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0]),
    ("lean_rate", "lean rate", True, "deg/year", [0.0, 0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0]),
    ("rel_depth", "median depth", False, "relative 0..1", [0.0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]),
    ("hinge_offset", "hinge offset", False, "m", [0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]),
    ("sag_ratio", "panel sag over span", False, "ratio", [0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]),
]


def _field_width(signed: bool) -> int:
    return 1 + (1 if signed else 0) + 3          # [present 1b][sign 1b if signed][magnitude 3b Gray]


PART_RECORD_BITS = 3 + sum(_field_width(s) for _, _, s, _, _ in FIELDS)
LINK_RECORD_BITS = 2 * PART_BITS
HEADER_BITS = 2 * PART_BITS

LAYOUT = {
    "header": f"[n_parts {PART_BITS}b][n_links {PART_BITS}b]",
    "per part": "[kind 3b] then per field [present 1b][sign 1b, signed fields only][magnitude 3b Gray]",
    "fields": [{"name": n, "from": v, "signed": s, "unit": u, "bands": b} for n, v, s, u, b in FIELDS],
    "per link": f"[part index {PART_BITS}b][attached to part index {PART_BITS}b]",
    "part record bits": PART_RECORD_BITS,
}


def _observed(comp: dict, what_prefix: str) -> Optional[float]:
    for o in sh.records(comp.get("observed"), "observed")[0]:
        if str(o.get("what", "")).startswith(what_prefix) and nu.number(o.get("value")) is not None:
            return float(o["value"])
    return None


def scene_values(scene: dict) -> List[dict]:
    """Pull the field values out of a scanner scene record. A value the record does not carry stays None (VOID)."""
    scene = scene if isinstance(scene, dict) else {}
    rates = {}
    for t in sh.records(scene.get("trends"), "trends")[0]:
        if isinstance(t.get("component"), str) and str(t.get("variable", "")).startswith("lean") and nu.number(t.get("rate")) is not None \
                and t.get("rate_per") == "years":
            rates[t["component"]] = float(t["rate"])
    out = []
    for c in sh.records(scene.get("components"), "components")[0]:
        cid = c.get("id") if isinstance(c.get("id"), str) else None  # an id that is not text ties to no trend or link
        out.append({"id": c.get("id"), "kind": c.get("kind", VOID),
                    "lean": _observed(c, "lean from true vertical"),
                    "lean_rate": rates.get(cid),
                    "rel_depth": _observed(c, "median depth"),
                    "hinge_offset": _observed(c, "hinge offset"),
                    "sag_ratio": _observed(c, "panel sag"),
                    "attached_to": sh.texts(c.get("attached_to"))[0]})
    return out


def _enc_field(v, signed, bands) -> str:
    if v is None:
        return "0" + ("0" if signed else "") + "000"
    s = ("1" if v < 0 else "0") if signed else ""
    return "1" + s + gray_bits(abs(v), bands)


def _dec_field(bits: str, signed: bool, bands: list, unit: str):
    if bits[0] == "0":
        return VOID, bits[_field_width(signed):]
    i = 1
    sign = 1
    if signed:
        sign = -1 if bits[1] == "1" else 1
        i = 2
    idx = gray_decode(int(bits[i:i + 3], 2))
    lo = bands[idx]
    hi = bands[idx + 1] if idx + 1 < len(bands) else None
    return {"band": idx, "magnitude_low": lo, "magnitude_high": hi, "sign": sign, "unit": unit}, bits[i + 3:]


class SceneBridgeEncoder:
    """Same interface shape as bridges/abstract_encoder.BinaryBridgeEncoder (not imported: separate repo)."""

    def __init__(self):
        self.modality = MODALITY
        self.bit_depth = 3
        self.encoding_version = ENCODING_VERSION
        self.input_geometry = None
        self.binary_output = None

    def from_geometry(self, geometry_data: dict):
        """geometry_data = the scanner's scene record (vision_sequence.to_scene output or hand-written)."""
        self.input_geometry = geometry_data
        return self

    def to_binary(self) -> str:
        if self.input_geometry is None:
            raise ValueError("No geometry loaded. Call from_geometry(scene) before to_binary().")
        parts = scene_values(self.input_geometry)
        ids = [p["id"] for p in parts]
        links = [(i, ids.index(a)) for i, p in enumerate(parts) for a in p["attached_to"] if a in ids]
        cap = 2 ** PART_BITS - 1
        if len(parts) > cap or len(links) > cap:
            raise ValueError(f"layout carries at most {cap} parts and {cap} links")
        bits = [bits_from_int(len(parts), PART_BITS), bits_from_int(len(links), PART_BITS)]
        for p in parts:
            k = p["kind"] if p["kind"] in KINDS else VOID
            bits.append(bits_from_int(KINDS.index(k), 3))
            for name, _, signed, _, bands in FIELDS:
                bits.append(_enc_field(p[name], signed, bands))
        for a, b in links:
            bits.append(bits_from_int(a, PART_BITS) + bits_from_int(b, PART_BITS))
        self.binary_output = "".join(bits)
        return self.binary_output

    def checksum(self, bitstring: str) -> str:
        return hashlib.sha256(bitstring.encode("utf-8")).hexdigest()

    def report(self) -> dict:
        return {"modality": self.modality, "bit_depth": self.bit_depth,
                "bits": len(self.binary_output) if self.binary_output else 0,
                "checksum": self.checksum(self.binary_output or ""),
                "encoding_version": self.encoding_version}


def decode(bits: str) -> dict:
    """Bitstring -> parts (kind, banded fields or VOID) and links by part index. Part names are not in the bits;
    the plain scene record keeps them, in the same order."""
    if any(ch not in "01" for ch in bits) or len(bits) < HEADER_BITS:
        raise ValueError("not a bitstring of this layout")
    n_parts, n_links = int(bits[:PART_BITS], 2), int(bits[PART_BITS:HEADER_BITS], 2)
    want = HEADER_BITS + n_parts * PART_RECORD_BITS + n_links * LINK_RECORD_BITS
    if len(bits) != want:
        raise ValueError(f"length {len(bits)} does not match header ({want})")
    rest = bits[HEADER_BITS:]
    parts = []
    for i in range(n_parts):
        k = int(rest[:3], 2)
        rec = {"index": i, "kind": KINDS[k] if k < len(KINDS) else VOID}
        rest = rest[3:]
        for name, _, signed, unit, bands in FIELDS:
            rec[name], rest = _dec_field(rest, signed, bands, unit)
        parts.append(rec)
    links = []
    for _ in range(n_links):
        links.append({"part": int(rest[:PART_BITS], 2), "attached_to": int(rest[PART_BITS:LINK_RECORD_BITS], 2)})
        rest = rest[LINK_RECORD_BITS:]
    return {"parts": parts, "links": links}


def reencode(decoded: dict) -> str:
    """Rebuild bits from a decode (band lower edge with its sign). Equal to the original bits = round trip holds."""
    bits = [bits_from_int(len(decoded["parts"]), PART_BITS), bits_from_int(len(decoded["links"]), PART_BITS)]
    for p in decoded["parts"]:
        bits.append(bits_from_int(KINDS.index(p["kind"]), 3))
        for name, _, signed, _, bands in FIELDS:
            f = p[name]
            if f == VOID:
                bits.append(_enc_field(None, signed, bands))
            else:
                s = ("1" if f["sign"] < 0 else "0") if signed else ""
                bits.append("1" + s + gray_bits(f["magnitude_low"], bands))
    for l in decoded["links"]:
        bits.append(bits_from_int(l["part"], PART_BITS) + bits_from_int(l["attached_to"], PART_BITS))
    return "".join(bits)


def encode_scene(scene: dict) -> dict:
    """The optional output: bits plus everything a reader needs to check them. The plain scene record stays beside it."""
    enc = SceneBridgeEncoder().from_geometry(scene)
    bits = enc.to_binary()
    dec = decode(bits)
    vals = scene_values(scene)
    inside = []
    for p, v in zip(dec["parts"], vals):
        for name, *_ in FIELDS:
            x = v[name]
            if x is None:
                continue
            f = p[name]
            hi = f["magnitude_high"]
            inside.append(f["magnitude_low"] <= abs(x) and (hi is None or abs(x) < hi)
                          and (f["sign"] < 0) == (x < 0))
    return {"bits": bits, "report": enc.report(), "layout": LAYOUT, "part_order": [v["id"] for v in vals],
            "decoded": dec, "round_trip_same_bits": reencode(dec) == bits,
            "every_value_inside_its_band": all(inside),
            "not_encodable_atm": "GIES octahedral tokens: no reading of scene parts onto O/I/X/D states exists",
            "provenance": "DERIVED from the scene record; band edges PROPOSED; layout from the bridge repo's "
                          "encoder conventions at d77b73e"}


if __name__ == "__main__":
    import vision_sequence as vs
    print(json.dumps(encode_scene(vs.gate_example()["scene"]), indent=1, default=str))
