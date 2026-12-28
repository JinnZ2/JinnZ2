#!/usr/bin/env python3
"""fix_claim_audit.py - does a proposed fix do what it claims? (PROPOSED v0.1)
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · fix-claim audit build · 2026-12-19 · co-authored, CC0

The need (owner, main channel 2026-12-18): "a tool that takes something, a proposed fix; traces the dependencies of
the proposed fix, analyze the energies and actually compares whether the fix does what it claims".

Built from two earlier pieces:
  inverse_knowledge_tree.py (claude.ai chat, July 2026): walk a claim's dependency nodes backward; compare claimed
      against demonstrated at each node; a terminal-gap gate so local overreach at the point of application cannot
      hide behind honest ancestors (it caught I-35W). Here "claimed vs demonstrated" is read off SCOPE: the range of
      conditions a node is claimed to hold over vs the range where it was shown to hold. The gap is computed, not
      hand-set.
  WO-DECAUDIT1 A7/A8 displacement ledger (bus, 2026-12-11..16): every claimed gain shows where the energy, labor,
      body load, material and waste moved, in joules; dollars only as a side column; unknowns are named VOID
      variables, never dropped.

FLOW
  case (JSON): claims + constants + ledger lines + dependency nodes + scenarios
     |
     v
  constants      interval values [lo, hi] with unit and tag; DERIVED constants carry a calc over other constants
  ledger lines   per measurand; effect removes (part of the gain) | adds (a cost the fix brings or moves);
                 value = calc over constants, interval arithmetic with unit check; a line resting on a VOID
                 constant is VOID (named), never zero, never dropped
  boundary       both sides counted: extraction, refining, manufacture, transport (legs named), use, maintenance,
                 replacement, body; a stage with no line at all is DROPPED_BOUNDARY
  verdict        per claim, the set of outcomes still possible given known lines and open VOIDs:
                   HOLDS        net at the whole boundary >= the low end of the claim
                   FALLS_SHORT  net >= 0 but below the claim (gain real, smaller than claimed)
                   REVERSES     net < 0 (the fix costs more of the measurand than it removes)
                   UNRESOLVED   more than one of the three is still possible; flip points named
                   NOT_A_GAIN_CLAIM  the claim's low end is <= 0, so it claims no gain (CLAIM_NOT_POSITIVE)
                   NOT_PHYSICAL / UNIT_AMBIGUOUS / UNIT_UNMAPPED / UNIT_UNCONFIRMED / UNIT_MISMATCH  the
                     measurand is money, a unit with two readings ("unit_map" answers which), a token with no
                     physical dimension, a word the case itself maps that the tool cannot check, or a claim or
                     line in another unit: no HOLDS / FALLS_SHORT / REVERSES is printed, the chain still is
                 a VOID adds-line can only lower the net, a VOID removes-line can only raise it, so a missing
                 record never decides the verdict on its own; it only keeps outcomes open
  claimant view  the same ledger counted only over lines the claimant counts; EXTERNALIZED when the claimant's
                 count reaches a better verdict than the whole boundary
  second law     a claim in any measurand must show where the energy went: an energy ledger in the same
                 functional unit, and at least one adds-line (VOID allowed) for every claim
  chain          dependency closure from the claim's terminal node; per-node scope gap; gates:
                   UNGROUNDED (node not in the case) > CONTRADICTED (a node shown not to hold) >
                   BORROWS (terminal gap > terminal_tol, or chain spend > chain_tol x nodes) >
                   UNMEASURED (a gap not yet known) > HOLDS
  overall        ledger and chain are printed separately; the overall line never averages them

Energy price: for a claim in another measurand (grams of PM, say), the known energy lines that serve it (field
`serves`, default all) divided by the known removal: an exchange rate, printed beside the verdict, not a verdict.

Tags on every value: OBSERVED (needs source) · DERIVED (needs calc) · PROPOSED (needs basis) · VOID (named variable,
unit, where to look). `checked: false` marks a value whose page was not read this pass; counted and printed.

Tolerances (terminal_tol 0.20, chain_tol 0.15) are the inverse knowledge tree's defaults, PROPOSED, declared in the
output and overridable per case. No other threshold is set by the tool.
"""
import argparse
import ast
import json
import re
import math
import sys
import unicodedata

TAGS = ("OBSERVED", "DERIVED", "PROPOSED", "VOID")
TAG_RANK = {"OBSERVED": 0, "DERIVED": 1, "PROPOSED": 2, "VOID": 3}
REQUIRED_STAGES = ("extraction", "refining", "manufacture", "transport", "use", "maintenance", "replacement", "body")
FLOWS = ("energy", "labor", "body_load", "material", "waste", "emission")
# money: currency codes and words (matched case-insensitively on every alphanumeric piece of a unit token, so
# "USD/gal", "dollars_per_hr" and "usd" all match) and currency signs (matched anywhere, so "$MJ" and "$/h"
# match). Tokens with a money reading and a physical one ("cop", "pound") are not here: they are in AMBIGUOUS_UNITS
# and the tool asks. Codes that are also unit words (CUP = Cuban peso, a cup is a volume) are left out. A currency
# missing from this set still gets no verdict: it is not in PHYSICAL_TOKENS either (UNIT_UNMAPPED).
MONEY_TOKENS = {
    "usd", "eur", "cad", "gbp", "jpy", "cny", "rmb", "inr", "aud", "nzd", "chf", "mxn", "brl", "krw", "rub",
    "sek", "nok", "dkk", "zar", "sgd", "hkd", "try", "pln", "ars", "clp", "aed", "sar", "egp", "ngn", "kes",
    "idr", "php", "thb", "vnd", "myr", "twd", "ils", "czk", "huf",
    "dollar", "dollars", "euro", "euros", "cent", "cents", "yen", "yuan", "renminbi", "rupee", "rupees",
    "peso", "pesos", "sterling", "franc", "francs", "krona", "kronor", "krone", "kroner", "ruble", "rubles",
    "rouble", "roubles", "money", "currency",
}
# physical unit tokens the tool knows (case-sensitive: MJ is not mJ). A measurand whose unit has a token outside this
# table, outside the case's own "unit_map", or in AMBIGUOUS_UNITS gets no HOLDS / FALLS_SHORT / REVERSES verdict:
# it asks for the mapping instead (WO-FIXCLAIM1 GPT NOTE-1 N3/N4). Counting units (per truck, per start) are physical
# denominators here: they count things, not money.
PHYSICAL_UNITS = {
    "energy": "J kJ MJ GJ TJ PJ EJ Wh kWh MWh GWh TWh Btu MMBtu therm kcal eV",
    "power": "W kW MW GW TW hp bhp",
    "work": "bhphr hphr",
    "mass": "ug mg g kg t tonne Mt kt Gt lb oz",
    "length": "mm cm m km in ft yd mi",
    "area": "ha acre",
    "volume": "mL L gal bbl qt cup",
    "time": "s min minutes h hr d day days wk yr year years",
    "temperature": "K C F degC degF",
    "amount": "mol kmol",
    "pressure": "Pa kPa MPa bar psi atm",
    "electric": "A Ah V",
    "count": "FU cycle cycles start starts regen truck trucks vehicle vehicles trip trips event events item items person plant",
    "ratio": "percent ppm ppb",
}
PHYSICAL_TOKENS = {tok: dim for dim, toks in PHYSICAL_UNITS.items() for tok in toks.split()}
# ISO 4217 currency codes and common crypto tickers, matched as whole tokens or pieces in upper case only (so the
# volume "cup" is not the Cuban peso "CUP"). A case cannot map one of these to a physical dimension. COP is left
# out: it is also a coefficient of performance, so it sits in AMBIGUOUS_UNITS and the tool asks.
CURRENCY_CODES = set("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BRL BSD BTN BWP BYN BZD CAD CDF CHF
CLP CNY CRC CUC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB EUR FJD FKP GBP GEL GHS GIP GMD GNF GTQ GYD HKD HNL
HRK HTG HUF IDR ILS INR IQD IRR ISK JMD JOD JPY KES KGS KHR KMF KPW KRW KWD KYD KZT LAK LBP LKR LRD LSL LYD MAD
MDL MGA MKD MMK MNT MOP MRU MUR MVR MWK MXN MYR MZN NAD NGN NIO NOK NPR NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR
RON RSD RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE SLL SOS SRD SSP STN SVC SYP SZL THB TJS TMT TND TOP TRY TTD TWD
TZS UAH UGX USD UYU UZS VES VND VUV WST XAF XCD XOF XPF YER ZAR ZMW ZWL
BTC XBT ETH USDT USDC BNB XRP SOL ADA DOGE DAI SAT SATS
""".split())
# tokens with more than one plausible reading: the tool asks which (a unit_map entry answers it), never guesses
AMBIGUOUS_UNITS = {
    "cop": "Colombian peso (money) or coefficient of performance (dimensionless)",
    "pound": "mass (lb), force (lbf) or money (GBP)",
    "pounds": "mass (lb), force (lbf) or money (GBP)",
    "ton": "short ton, long ton, metric tonne or refrigeration ton (power)",
    "tons": "short ton, long ton, metric tonne or refrigeration ton (power)",
    "cal": "small calorie or food Calorie (kcal)",
}
MONEY_SIGNS = set("$\u00a2\u00a3\u00a5\u20ac\u20b9\u20a9\u20bd\u20ba\u20b1\u20aa\u20ab")  # $ ¢ £ ¥ € ₹ ₩ ₽ ₺ ₱ ₪ ₫
# every other sign in the Unicode currency block (U+20A0-U+20C0, incl. ₿ ₦ ₴ ₵ ₸ ₲ ₡ ₭ ₮ ₼ ₾ ₨), the baht ฿, and the
# full-width and small forms of $ ¢ £ ¥
MONEY_SIGNS |= {chr(c) for c in range(0x20A0, 0x20C1)} | set("\u0e3f\uff04\uffe0\uffe1\uffe5\ufe69\u17db\u060b")
DEFAULT_TERMINAL_TOL = 0.20
DEFAULT_CHAIN_TOL = 0.15
INF = float("inf")
MAX_EXP = 12   # largest exponent, in a calc ("x ** 12") and in a unit ("yr^12")
CURRENCY_CODES_LOWER = {c.lower() for c in CURRENCY_CODES}


class AuditError(Exception):
    pass


# ---------------------------------------------------------------------------------------------- units
def parse_unit(s):
    """'J gal^-1 h' -> {'J': 1, 'gal': -1, 'h': 1}; '1' or '' -> {}."""
    out = {}
    for tok in (s or "").split():
        if tok == "1":
            continue
        if "^" in tok:
            name, exp = tok.split("^", 1)
            try:
                e = int(exp)
            except ValueError:
                raise AuditError("BAD_UNIT: %r: an exponent must be a whole number" % tok)
            if abs(e) > MAX_EXP:
                # Vibe NOTE-3 F15: 'MJ yr^999' scored; units keep the same -12..12 limit as calc exponents
                raise AuditError("BAD_UNIT: %r: an exponent must be from -%d to %d" % (tok, MAX_EXP, MAX_EXP))
        else:
            name, e = tok, 1
        out[name] = out.get(name, 0) + e
    return {k: v for k, v in out.items() if v}


def unit_str(u):
    if not u:
        return "1"
    return " ".join(k if v == 1 else "%s^%d" % (k, v) for k, v in sorted(u.items()))


def unit_mul(a, b, sign=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + sign * v
    return {k: v for k, v in out.items() if v}


def _pieces(tok):
    return [p for p in re.split(r"[^0-9A-Za-z]+", tok) if p]


def text_has_money(text):
    """money in free words or a unit token: a currency sign anywhere, a currency word or code (any case) as a
    piece, or an ISO 4217 / crypto code in upper case as a piece or glued to a unit ('kUSD', 'GBPgal')."""
    text = text or ""
    # Vibe NOTE-3 F12: 18 currency signs (U+00A4, U+058F, U+FDFC, U+FFE6, U+1E2FF ...) were missing from the list;
    # every character Unicode puts in the currency-symbol category (Sc) counts now, the list stays for the
    # full-width and small forms
    if any(ch in MONEY_SIGNS or unicodedata.category(ch) == "Sc" for ch in text):
        return True
    for p in _pieces(text):
        if p.lower() in MONEY_TOKENS or p.upper() == p and p in CURRENCY_CODES:
            return True
        if p.lower().startswith(("usd", "eur", "gbp", "jpy", "cad")) or p.lower().endswith(("usd", "eur", "gbp")):
            return True
    return False


def has_money(u):
    """True if any unit token names money. Splits each token on every non-alphanumeric character, so a
    compound token ('USD/gal', 'dollars_per_hr') cannot hide a currency; a currency sign anywhere counts;
    glued forms ('kUSD', 'usdgal') count too."""
    return any(text_has_money(k) for k in u)


def finite_number(x, where):
    """a typed number must be a real, finite number: not NaN, not inf, not null, not a bool or a string."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise AuditError("BAD_NUMBER: %s is %r, not a finite number" % (where, x))
    try:
        f = float(x)      # Vibe NOTE-3 F11: an integer too large for a float raised a raw OverflowError
    except OverflowError:
        raise AuditError("BAD_NUMBER: %s is an integer too large for a float" % where)
    if not math.isfinite(f):
        raise AuditError("BAD_NUMBER: %s is %r, not a finite number" % (where, x))
    return f


def finite_pair(v, where):
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        raise AuditError("BAD_INTERVAL: %s is %r, not a [lo, hi] pair" % (where, v))
    lo, hi = finite_number(v[0], where + " lo"), finite_number(v[1], where + " hi")
    if lo > hi:
        raise AuditError("BAD_INTERVAL: %s [%g, %g] has lo > hi" % (where, lo, hi))
    return lo, hi


MAP_DIMENSIONS = set(PHYSICAL_UNITS) | {"dimensionless"}


def unit_status(u, unit_map=None):
    """(gate, detail) for a parsed unit. gate: None (physical) | NOT_PHYSICAL (money) | UNIT_AMBIGUOUS | UNIT_UNMAPPED
    | UNIT_UNCONFIRMED (a word the tool does not know, mapped only by the case).
    A unit_map entry answers an ambiguous token (COP, pound, ton, cal) and then the claim scores. Mapping a word the
    tool does not know gives UNIT_UNCONFIRMED, not a verdict (Vibe NOTE-3 V4). It cannot map money away: money in
    the token or in the answer stays NOT_PHYSICAL, and the answer must start with a named dimension."""
    unit_map = unit_map or {}
    if has_money(u):
        return "NOT_PHYSICAL", "money: %s" % unit_str(u)
    for k in u:
        if k in PHYSICAL_TOKENS:
            continue
        # Vibe NOTE-3 F12: a currency code glued in upper case ('kAED', 'AEDgal', 'BTCgal'), or a currency code in
        # lower case as a piece of a token the case maps ('xof', 'btc'), may name money: no verdict
        code = [c for c in CURRENCY_CODES if len(k) > len(c) and (k.startswith(c) or k.endswith(c))]
        if not code and k in unit_map:
            code = [p for p in _pieces(k) if p.lower() in CURRENCY_CODES_LOWER]
        if code:
            return "NOT_PHYSICAL", "%s may name money (currency code %s in it): write the unit in known units" % (
                k, code[0].upper())
    for k in u:
        if k in unit_map and text_has_money(unit_map[k]):
            return "NOT_PHYSICAL", "unit_map answers %s with money: %r" % (k, unit_map[k])
    amb = [(k, p) for k in u if k not in unit_map for p in _pieces(k) if p.lower() in AMBIGUOUS_UNITS]
    if amb:
        return "UNIT_AMBIGUOUS", "; ".join("%s in %s = %s? map %s in unit_map" % (p, k, AMBIGUOUS_UNITS[p.lower()], k)
                                           for k, p in amb)
    unk = [k for k in u if k not in unit_map and k not in PHYSICAL_TOKENS]
    if unk:
        hint = " (units are tokens with spaces and ^: write MJ h^-1, not MJ/h)" if any("/" in k for k in unk) else ""
        return "UNIT_UNMAPPED", "no physical dimension for %s: write it in known units%s" % (", ".join(unk), hint)
    # Vibe NOTE-3 V4: a word the tool does not know, mapped by the case to a dimension ('loonie': 'energy'), is the
    # author's word only; the tool cannot check what it measures, so it gives no verdict. A unit_map entry still
    # answers a token the tool asked about (COP, pound, ton, cal), because there the tool knows the readings.
    own = [k for k in u if k in unit_map and k not in PHYSICAL_TOKENS
           and not any(p.lower() in AMBIGUOUS_UNITS for p in _pieces(k))]
    if own:
        return "UNIT_UNCONFIRMED", "; ".join("%s is the case's own word, mapped to %r: the tool cannot check what it "
                                             "measures; write it in known units for a verdict" % (k, unit_map[k])
                                             for k in own)
    return None, ""


def calc_repeats(expr):
    """names that appear more than once in a calc (interval arithmetic treats each use as independent)."""
    try:
        names = [n.id for n in ast.walk(ast.parse(expr, mode="eval")) if isinstance(n, ast.Name)]
    except SyntaxError:
        return []
    return sorted({n for n in names if names.count(n) > 1})


# ------------------------------------------------------------------------------------ interval values
class Q:
    """Interval quantity [lo, hi] with a unit. void=True means unknown (named elsewhere)."""
    __slots__ = ("lo", "hi", "unit", "void")

    def __init__(self, lo, hi, unit, void=False):
        self.lo, self.hi, self.unit, self.void = lo, hi, unit, void

    def __repr__(self):
        return "Q(%r, %r, %s%s)" % (self.lo, self.hi, unit_str(self.unit), ", VOID" if self.void else "")


def _fin(q, op):
    """Vibe NOTE-3 F11: two finite 1e308 lines summed to inf and printed HOLDS. Every interval result must be finite."""
    if not q.void and not (math.isfinite(q.lo) and math.isfinite(q.hi)):
        raise AuditError("BAD_NUMBER: %s gives [%s, %s], too large for a float" % (op, q.lo, q.hi))
    return q


def q_add(a, b, sign=1):
    if a.unit != b.unit:
        raise AuditError("UNIT_MISMATCH: %s %s %s" % (unit_str(a.unit), "+" if sign > 0 else "-", unit_str(b.unit)))
    if a.void or b.void:
        return Q(None, None, a.unit, True)
    if sign > 0:
        return _fin(Q(a.lo + b.lo, a.hi + b.hi, a.unit), "a sum")
    return _fin(Q(a.lo - b.hi, a.hi - b.lo, a.unit), "a difference")


def q_mul(a, b):
    u = unit_mul(a.unit, b.unit)
    if a.void or b.void:
        return Q(None, None, u, True)
    ps = [a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi]
    return _fin(Q(min(ps), max(ps), u), "a product")


def q_div(a, b):
    u = unit_mul(a.unit, b.unit, -1)
    if a.void or b.void:
        return Q(None, None, u, True)
    if b.lo <= 0 <= b.hi:
        raise AuditError("DIVIDE_BY_INTERVAL_WITH_ZERO: [%g, %g]" % (b.lo, b.hi))
    r = q_mul(a, _fin(Q(1.0 / b.hi, 1.0 / b.lo, {}), "a quotient"))
    return Q(r.lo, r.hi, u)


def q_pow(a, n):
    u = {k: v * n for k, v in a.unit.items()}
    if a.void:
        return Q(None, None, u, True)
    if n < 0:
        return q_div(Q(1.0, 1.0, {}), q_pow(a, -n))
    try:
        ends = [a.lo ** n, a.hi ** n]
    except OverflowError:
        raise AuditError("BAD_NUMBER: a power gives a number too large for a float")
    if not all(math.isfinite(x) for x in ends):
        raise AuditError("BAD_NUMBER: a power gives a number too large for a float")
    lo, hi = min(ends), max(ends)
    if n % 2 == 0 and a.lo < 0 < a.hi:
        lo = 0.0
    return Q(lo, hi, u)


def eval_calc(expr, lookup):
    """Safe interval evaluation of +, -, *, /, ** (integer exponent), numbers and constant names."""
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise AuditError("BAD_CALC: %r (%s)" % (expr, e))

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            v = finite_number(n.value, "number in calc %r" % expr)
            return Q(v, v, {})
        if isinstance(n, ast.Name):
            return lookup(n.id)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = ev(n.operand)
            if isinstance(n.op, ast.UAdd) or v.void:
                return v
            return Q(-v.hi, -v.lo, v.unit)
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, ast.Pow):
                if not (isinstance(n.right, ast.Constant) and isinstance(n.right.value, int)
                        and not isinstance(n.right.value, bool) and abs(n.right.value) <= MAX_EXP):
                    raise AuditError("BAD_CALC: exponent must be an integer literal from -12 to 12 in %r" % expr)
                return q_pow(ev(n.left), n.right.value)
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Add):
                return q_add(a, b)
            if isinstance(n.op, ast.Sub):
                return q_add(a, b, -1)
            if isinstance(n.op, ast.Mult):
                return q_mul(a, b)
            if isinstance(n.op, ast.Div):
                return q_div(a, b)
        raise AuditError("BAD_CALC: %r uses %s, which is not allowed" % (expr, type(n).__name__))

    try:
        q = ev(tree)
    except OverflowError:
        raise AuditError("BAD_NUMBER: %r overflows" % expr)
    if not q.void and not (math.isfinite(q.lo) and math.isfinite(q.hi)):
        raise AuditError("BAD_NUMBER: %r gives a non-finite value [%s, %s]" % (expr, q.lo, q.hi))
    return q


def calc_names(expr):
    try:
        return sorted({n.id for n in ast.walk(ast.parse(expr, mode="eval")) if isinstance(n, ast.Name)})
    except SyntaxError:
        return []


# ---------------------------------------------------------------------------------------- the audit
class Audit:
    def __init__(self, case, scenario=None):
        self.case = case
        self.scenario = scenario
        self.flags = []          # (code, where, detail)
        self.const = {}          # id -> spec (scenario overrides applied)
        self.qcache = {}
        self.void_vars = {}      # constant id -> spec, for VOID constants actually used
        self.weakest = {}        # const id -> weakest tag it rests on
        self._stack = []
        self.mismatched = set()  # line ids whose calc unit differs from the measurand unit
        self._prepare()

    # -- setup
    def flag(self, code, where, detail=""):
        self.flags.append((code, where, detail))

    def _prepare(self):
        c = self.case
        consts = {k: dict(v) for k, v in c.get("constants", {}).items()}
        nodes = {k: dict(v) for k, v in c.get("nodes", {}).items()}
        if self.scenario:
            sc = c.get("scenarios", {}).get(self.scenario)
            if sc is None:
                raise AuditError("NO_SCENARIO: %s (have: %s)" % (self.scenario, ", ".join(c.get("scenarios", {}))))
            for k, v in sc.get("constants", {}).items():
                consts[k] = dict(consts.get(k, {}), **v)
                if "calc" not in v and ("lo" in v or "value" in v):
                    consts[k].pop("calc", None)
            for k, v in sc.get("nodes", {}).items():
                base = nodes.get(k, {})
                merged = dict(base, **{kk: vv for kk, vv in v.items() if kk != "scope"})
                if "scope" in v:
                    sc_scope = {var: dict(base.get("scope", {}).get(var, {}), **spec)
                                for var, spec in v["scope"].items()}
                    merged["scope"] = dict(base.get("scope", {}), **sc_scope)
                nodes[k] = merged
        self.const = consts
        self.nodes = nodes
        self.measurands = c.get("measurands", {})
        self.lines = c.get("lines", [])
        self.claims = c.get("claims", [])
        self.boundary = list(c.get("boundary", REQUIRED_STAGES))
        self.terminal_tol = finite_number(c.get("terminal_tol", DEFAULT_TERMINAL_TOL), "terminal_tol")
        self.chain_tol = finite_number(c.get("chain_tol", DEFAULT_CHAIN_TOL), "chain_tol")
        for name, t in (("terminal_tol", self.terminal_tol), ("chain_tol", self.chain_tol)):
            if not 0 <= t <= 1:
                raise AuditError("BAD_NUMBER: %s %g is a share, so it must be from 0 to 1" % (name, t))
        um = c.get("unit_map", {})
        if not isinstance(um, dict) or not all(isinstance(k, str) and isinstance(v, str) and v.strip()
                                               for k, v in um.items()):
            raise AuditError("BAD_UNIT_MAP: unit_map is {token: physical dimension in words}")
        for k, v in um.items():
            first = re.split(r"[^a-z]+", v.strip().lower())[0]
            if first not in MAP_DIMENSIONS and not text_has_money(v):
                raise AuditError("BAD_UNIT_MAP: %s = %r: start the answer with one of %s"
                                 % (k, v, ", ".join(sorted(MAP_DIMENSIONS))))
        self.unit_map = um

    # -- constants
    def constant(self, cid):
        if cid in self.qcache:
            return self.qcache[cid]
        spec = self.const.get(cid)
        if spec is None:
            raise AuditError("UNKNOWN_NAME: %s" % cid)
        if cid in self._stack:
            raise AuditError("CONST_CYCLE: %s" % " -> ".join(self._stack + [cid]))
        self._stack.append(cid)
        try:
            q = self._constant(cid, spec)
        finally:
            self._stack.pop()
        self.qcache[cid] = q
        return q

    def _constant(self, cid, spec):
        tag = spec.get("tag")
        unit = parse_unit(spec.get("unit", "1"))
        if tag not in TAGS:
            self.flag("BAD_TAG", cid, repr(tag))
        if has_money(unit):
            self.flag("MONEY_UNIT", cid, "dollars are a side column, never a value in the ledger")
        else:
            g, why = unit_status(unit, self.unit_map)
            if g:
                self.flag(g, cid, why)
        if spec.get("calc") and calc_repeats(spec["calc"]):
            self.flag("INTERVAL_DEPENDENCY", cid, "%s used more than once: the interval encloses the value but can be "
                      "wider than the exact range" % ", ".join(calc_repeats(spec["calc"])))
        if tag == "VOID":
            if not spec.get("unit") or not spec.get("where_to_look"):
                self.flag("VOID_UNNAMED", cid, "a VOID needs unit and where_to_look")
            self.void_vars[cid] = spec
            self.weakest[cid] = "VOID"
            return Q(None, None, unit, True)
        if tag == "OBSERVED" and not spec.get("source"):
            self.flag("NO_SOURCE", cid)
        if tag == "PROPOSED" and not spec.get("basis"):
            self.flag("NO_BASIS", cid, "a PROPOSED value needs basis")
        if "calc" in spec:
            q = eval_calc(spec["calc"], self.constant)
            weakest = max([TAG_RANK[self.weakest.get(n, "OBSERVED")] for n in calc_names(spec["calc"])] +
                          [TAG_RANK.get(tag, 0)])
            self.weakest[cid] = TAGS[weakest]
            if q.unit != unit:
                self.flag("UNIT_MISMATCH", cid, "calc gives %s, declared %s" % (unit_str(q.unit), unit_str(unit)))
            return Q(q.lo, q.hi, unit, q.void)
        if tag == "DERIVED":
            self.flag("NO_BASIS", cid, "a DERIVED value needs calc")
        if "value" in spec:
            lo = hi = finite_number(spec["value"], "constant %s value" % cid)
        elif "lo" in spec and "hi" in spec:
            lo, hi = finite_pair([spec["lo"], spec["hi"]], "constant %s" % cid)
        else:
            raise AuditError("NO_VALUE: %s has neither value nor lo/hi nor calc" % cid)
        self.weakest[cid] = tag if tag in TAGS else "PROPOSED"
        return Q(lo, hi, unit)

    # -- lines
    def line_value(self, ln):
        m = self.measurands.get(ln.get("measurand"))
        if m is None:
            raise AuditError("UNKNOWN_MEASURAND: %s in line %s" % (ln.get("measurand"), ln.get("id")))
        unit = parse_unit(m["unit"])
        tag = ln.get("tag")
        names = calc_names(ln["calc"]) if "calc" in ln else []
        if tag == "VOID" and "calc" not in ln:
            if not ln.get("variable") or not ln.get("where_to_look"):
                self.flag("VOID_UNNAMED", ln.get("id"), "a VOID line needs variable and where_to_look")
            return Q(None, None, unit, True), "VOID", []
        if "calc" not in ln:
            raise AuditError("NO_VALUE: line %s has no calc and is not VOID" % ln.get("id"))
        q = eval_calc(ln["calc"], self.constant)
        if q.unit != unit:
            if ln.get("id") not in self.mismatched:
                self.flag("UNIT_MISMATCH", ln.get("id"), "calc gives %s, measurand is %s" % (unit_str(q.unit), unit_str(unit)))
            self.mismatched.add(ln.get("id"))
        if calc_repeats(ln["calc"]) and ("INTERVAL_DEPENDENCY", ln.get("id")) not in {(a, b) for a, b, _ in self.flags}:
            self.flag("INTERVAL_DEPENDENCY", ln.get("id"), "%s used more than once: the interval encloses the value but "
                      "can be wider than the exact range, so a definite verdict may print UNRESOLVED"
                      % ", ".join(calc_repeats(ln["calc"])))
        voids = sorted(n for n in names if self.weakest.get(n) == "VOID" or self._rests_on_void(n))
        weakest = max([TAG_RANK[self.weakest.get(n, "OBSERVED")] for n in names] + [TAG_RANK.get(tag, 0)])
        return Q(q.lo, q.hi, unit, q.void), TAGS[weakest], voids

    def _rests_on_void(self, cid):
        spec = self.const.get(cid, {})
        if spec.get("tag") == "VOID":
            return True
        return any(self._rests_on_void(n) for n in calc_names(spec.get("calc", "")))

    def void_roots(self, names):
        out = []
        for n in names:
            spec = self.const.get(n, {})
            if spec.get("tag") == "VOID":
                out.append(n)
            else:
                out.extend(self.void_roots(calc_names(spec.get("calc", ""))))
        return sorted(set(out))

    # -- flip point: a VOID line resting on one VOID constant, affine in it, others at midpoints
    def flip(self, ln, threshold):
        roots = self.void_roots(calc_names(ln.get("calc", "")))
        if len(roots) != 1:
            return None
        v = roots[0]

        def at(x):
            def lookup(name):
                if name == v:
                    return Q(x, x, parse_unit(self.const[v].get("unit", "1")))
                q = self.constant(name) if self.const.get(name, {}).get("tag") != "VOID" and not self._rests_on_void(name) \
                    else self._mid_with(name, v, x)
                mid = (q.lo + q.hi) / 2.0
                return Q(mid, mid, q.unit)
            return eval_calc(ln["calc"], lookup).lo

        f0, f1, f2 = at(0.0), at(1.0), at(2.0)
        k = f1 - f0
        if k == 0 or not math.isclose(f2 - f1, k, rel_tol=1e-9, abs_tol=1e-12):
            return None
        return {"variable": v, "unit": self.const[v].get("unit", "1"), "value": (threshold - f0) / k,
                "direction": "above" if k > 0 else "below"}

    def _mid_with(self, name, v, x):
        spec = self.const[name]

        def lookup(n):
            if n == v:
                return Q(x, x, parse_unit(self.const[v].get("unit", "1")))
            q = self.constant(n) if not self._rests_on_void(n) else self._mid_with(n, v, x)
            mid = (q.lo + q.hi) / 2.0
            return Q(mid, mid, q.unit)
        return eval_calc(spec["calc"], lookup)

    # -- ledger per measurand
    def ledger(self, measurand, claimant_only=False, serves=None):
        rows, known_rm, known_ad = [], Q(0.0, 0.0, parse_unit(self.measurands[measurand]["unit"])), None
        known_ad = Q(0.0, 0.0, known_rm.unit)
        void_rm, void_ad = [], []
        for ln in self.lines:
            if ln.get("measurand") != measurand:
                continue
            if claimant_only and not ln.get("claimant_counts", True):
                continue
            if serves and ln.get("serves") and serves not in ln["serves"]:
                continue
            q, weakest, voids = self.line_value(ln)
            row = {"id": ln["id"], "effect": ln.get("effect"), "stage": ln.get("stage"), "flow": ln.get("flow"),
                   "what": ln.get("what", ""), "at": ln.get("at", ""), "q": q, "rests_on": weakest,
                   "void_vars": voids or ([ln.get("variable")] if q.void and ln.get("variable") else []),
                   "claimant_counts": ln.get("claimant_counts", True), "line": ln}
            rows.append(row)
            if ln.get("effect") not in ("removes", "adds"):
                self.flag("BAD_EFFECT", ln.get("id"), repr(ln.get("effect")))
                continue
            if q.void:
                (void_rm if ln["effect"] == "removes" else void_ad).append(row)
            elif ln["effect"] == "removes":
                known_rm = q_add(known_rm, q)
            else:
                known_ad = q_add(known_ad, q)
        net = q_add(known_rm, known_ad, -1)
        return {"rows": rows, "removes": known_rm, "adds": known_ad, "net": net,
                "void_removes": void_rm, "void_adds": void_ad}

    @staticmethod
    def outcomes(net, claim, open_down, open_up):
        if claim.void:
            return ["UNMEASURED_CLAIM"]
        if claim.lo <= 0:
            return ["NOT_A_GAIN_CLAIM"]
        lo = -INF if open_down else net.lo
        hi = INF if open_up else net.hi
        c = claim.lo
        poss = []
        if lo < 0:
            poss.append("REVERSES")
        if hi >= 0 and lo < c:
            poss.append("FALLS_SHORT")
        if hi >= c:
            poss.append("HOLDS")
        return poss

    @staticmethod
    def verdict_of(poss):
        return poss[0] if len(poss) == 1 else "UNRESOLVED"

    # -- chain
    def closure(self, root):
        seen, missing, stack = [], [], [root]
        while stack:
            nid = stack.pop()
            if nid in seen or nid in missing:
                continue
            node = self.nodes.get(nid)
            if node is None:
                missing.append(nid)
                continue
            seen.append(nid)
            stack.extend(node.get("requires", []))
        return seen, missing

    def node_gap(self, nid):
        """(gap, held, detail). gap = largest share of a claimed condition range not demonstrated; None = unknown."""
        node = self.nodes[nid]
        if node.get("tag") not in TAGS:
            self.flag("BAD_TAG", nid, repr(node.get("tag")))
        if node.get("tag") == "OBSERVED" and not node.get("source"):
            self.flag("NO_SOURCE", nid)
        scope = node.get("scope", {})
        if not scope:
            d = node.get("demonstrated", "void")
            if d not in ("yes", "no", "void"):
                raise AuditError("BAD_DEMONSTRATED: node %s demonstrated is %r, not yes / no / void" % (nid, d))
            return ({"yes": 0.0, "no": 1.0}.get(d), 0.0, {"demonstrated": d})
        gaps, held, detail = [], [], {}
        for var, spec in scope.items():
            a, b = finite_pair(spec.get("claimed"), "node %s %s claimed" % (nid, var))
            dem = spec.get("demonstrated", "void")
            if dem == "void":
                gaps.append(None)
                detail[var] = "claimed [%g, %g], demonstrated VOID" % (a, b)
                continue
            if dem == "none":
                gaps.append(1.0)
                detail[var] = "claimed [%g, %g], demonstrated NONE (searched)" % (a, b)
                continue
            c, d = finite_pair(dem, "node %s %s demonstrated" % (nid, var))
            if not (math.isfinite(b - a) and math.isfinite(d - c)):
                # Vibe NOTE-3 F11: [-1e308, 1e308] has a width of inf, the gap came out NaN and the chain HOLDS
                raise AuditError("BAD_INTERVAL: node %s %s: a range is too wide to compute (its width overflows)"
                                 % (nid, var))
            width = b - a
            ov = max(0.0, min(b, d) - max(a, c))
            if width <= 0:
                g = 0.0 if c <= a <= d else 1.0
                h = 0.0
            else:
                g = 1.0 - ov / width
                h = max(0.0, (d - c) - ov) / width
            gaps.append(round(g, 4))
            held.append(round(h, 4))
            detail[var] = "claimed [%g, %g], demonstrated [%g, %g], uncovered %.2f" % (a, b, c, d, g)
        known = [g for g in gaps if g is not None]
        gap = max(known) if known and None not in gaps else (None if not known else ("PARTIAL", max(known)))
        return gap, (max(held) if held else 0.0), detail

    def chain(self, terminal):
        if not terminal:
            return {"verdict": "NO_CHAIN", "nodes": [], "missing": [], "spend": 0.0, "terminal_gap": None,
                    "contradicted": [], "unknown": [], "per_node": {}}
        reached, missing = self.closure(terminal)
        per, spend, unknown, contradicted = {}, 0.0, [], []
        terminal_gap = None
        for nid in reached:
            g, h, det = self.node_gap(nid)
            node = self.nodes[nid]
            if node.get("contradicted"):
                con = node["contradicted"]
                if con.get("tag") not in ("OBSERVED", "DERIVED") or not con.get("source"):
                    self.flag("CONTRADICTION_NO_BASIS", nid, "needs an OBSERVED or DERIVED source")
                else:
                    contradicted.append(nid)
            if isinstance(g, tuple):
                unknown.append(nid)
                g_known = g[1]
            elif g is None:
                unknown.append(nid)
                g_known = None
            else:
                g_known = g
            if g_known is not None:
                spend += g_known
            per[nid] = {"gap": g_known, "complete": not (g is None or isinstance(g, tuple)), "held": h,
                        "detail": det, "says": node.get("says", ""), "tag": node.get("tag")}
            if nid == terminal:
                terminal_gap = g_known
        if missing:
            v = "UNGROUNDED"
        elif contradicted:
            v = "CONTRADICTED"
        elif (terminal_gap is not None and terminal_gap > self.terminal_tol) or \
                spend > self.chain_tol * max(len(reached), 1):
            v = "BORROWS"
        elif unknown:
            v = "UNMEASURED"
        else:
            v = "HOLDS"
        return {"verdict": v, "nodes": reached, "missing": missing, "spend": round(spend, 4),
                "terminal_gap": terminal_gap, "contradicted": contradicted, "unknown": unknown, "per_node": per}

    # -- whole run
    def run(self):
        out = {"case": self.case.get("id"), "fix": self.case.get("fix"), "scenario": self.scenario or "base",
               "functional_unit": self.case.get("functional_unit"), "claims": [], "boundary": {},
               "energy": [], "tolerances": {"terminal_tol": self.terminal_tol, "chain_tol": self.chain_tol}}
        for mid, m in self.measurands.items():
            if has_money(parse_unit(m.get("unit", ""))):
                self.flag("MONEY_DENOMINATOR", mid, "money cannot be a measurand or denominator")
            else:
                g, why = unit_status(parse_unit(m.get("unit", "")), self.unit_map)
                if g:
                    self.flag(g, mid, why)
        missing_req = [s for s in REQUIRED_STAGES if s not in self.boundary]
        for s in missing_req:
            self.flag("BOUNDARY_NARROWED", s, "a required stage was removed from the boundary")
        stages = {}
        for ln in self.lines:
            stages.setdefault(ln.get("stage"), []).append(ln["id"])
            if ln.get("flow") and ln["flow"] not in FLOWS:
                self.flag("BAD_FLOW", ln["id"], repr(ln.get("flow")))
            if ln.get("stage") == "transport" and not ln.get("legs"):
                self.flag("TRANSPORT_LEGS_UNNAMED", ln["id"], "name the legs (semi, rail, ship ...)")
            if ln.get("tag") == "OBSERVED" and not ln.get("source"):
                self.flag("NO_SOURCE", ln["id"])
        for s in list(self.boundary) + missing_req:
            out["boundary"][s] = stages.get(s, [])
            if not stages.get(s):
                self.flag("DROPPED_BOUNDARY", s, "no line at all, not even VOID")
        unchecked = sorted(k for k, v in self.const.items() if v.get("checked") is False)
        for claim in self.claims:
            out["claims"].append(self.run_claim(claim))
        claimed_ms = {c["measurand"] for c in self.claims}
        for mid in [k for k in self.measurands if k not in claimed_ms]:
            led = self.ledger(mid)
            out["energy"].append({"measurand": mid, "unit": self.measurands[mid]["unit"],
                                  "kind": self.measurands[mid].get("kind", ""),
                                  "fu": self.measurands[mid].get("fu"), "ledger": led})
        out["void_vars"] = {k: {"unit": v.get("unit"), "where_to_look": v.get("where_to_look", ""),
                                "what": v.get("what", "")} for k, v in sorted(self.void_vars.items())}
        out["void_lines"] = sorted({r["id"] for c in out["claims"] for r in c["ledger"]["rows"] if r["q"].void} |
                                   {r["id"] for e in out["energy"] for r in e["ledger"]["rows"] if r["q"].void})
        out["unchecked"] = unchecked
        out["flags"] = sorted(set(self.flags))
        return out

    def run_claim(self, claim):
        mid = claim["measurand"]
        m = self.measurands.get(mid)
        if m is None:
            raise AuditError("UNKNOWN_MEASURAND: %s in claim %s" % (mid, claim.get("id")))
        cq = eval_calc(claim["calc"], self.constant) if "calc" in claim else Q(None, None, parse_unit(m["unit"]), True)
        if not cq.void and cq.unit != parse_unit(m["unit"]):
            self.flag("UNIT_MISMATCH", claim["id"], "claim gives %s, measurand is %s" % (unit_str(cq.unit), m["unit"]))
        led = self.ledger(mid)
        cl_led = self.ledger(mid, claimant_only=True)
        res = {"id": claim["id"], "text": claim.get("text", ""), "measurand": mid, "unit": m["unit"],
               "claim": cq, "ledger": led}
        if not any(r["effect"] == "adds" for r in led["rows"]):
            self.flag("NO_DISPLACEMENT_COUNTED", claim["id"], "no adds-line: where did the energy go?")
        if m.get("kind") != "energy":
            same_fu = [k for k, v in self.measurands.items() if v.get("kind") == "energy" and v.get("fu") == m.get("fu")]
            if not any(ln.get("measurand") in same_fu for ln in self.lines):
                self.flag("GAIN_WITHOUT_ENERGY_ACCOUNT", claim["id"], "no energy ledger in the same functional unit")
        gate, why = unit_status(parse_unit(m["unit"]), self.unit_map)
        mapped = {k: self.unit_map[k] for k in parse_unit(m["unit"]) if k in self.unit_map}
        if mapped and not gate:
            # a case's own mapping is the author's word, not checked by the tool: say so on the verdict
            res["unit_mapped"] = mapped
            self.flag("UNIT_MAPPED_BY_CASE", claim["id"], "; ".join("%s = %s" % kv for kv in sorted(mapped.items())))
        bad_lines = sorted(r["id"] for r in led["rows"] if r["id"] in self.mismatched)
        if not gate and ((not cq.void and cq.unit != parse_unit(m["unit"])) or bad_lines):
            gate, why = "UNIT_MISMATCH", "claim or lines in another unit: %s" % (", ".join(bad_lines) or "claim")
        if gate:
            # no HOLDS / FALLS_SHORT / REVERSES on a quantity that is not one physical dimension (GPT NOTE-1 N3)
            res["possible"] = [gate]
            res["ledger_verdict"] = gate
            res["claimant_verdict"] = gate
            res["unit_gate"] = why
        elif cq.void:
            res["possible"] = ["UNMEASURED_CLAIM"]
            res["ledger_verdict"] = "UNMEASURED_CLAIM"
            res["claimant_verdict"] = "UNMEASURED_CLAIM"
        elif cq.lo <= 0:
            # a claim whose low end is zero or negative claims no gain; HOLDS / FALLS_SHORT / REVERSES are
            # defined against a positive claim, so none of them is printed (a zero claim met by a zero net
            # is not a fix that works)
            self.flag("CLAIM_NOT_POSITIVE", claim["id"], "claim low end %s %s: no gain is claimed" % (fmt(cq.lo), m["unit"]))
            res["possible"] = ["NOT_A_GAIN_CLAIM"]
            res["ledger_verdict"] = "NOT_A_GAIN_CLAIM"
            res["claimant_verdict"] = "NOT_A_GAIN_CLAIM"
            res["claimant_net"] = cl_led["net"]
        else:
            poss = self.outcomes(led["net"], cq, bool(led["void_adds"]), bool(led["void_removes"]))
            res["possible"] = poss
            res["ledger_verdict"] = self.verdict_of(poss)
            cposs = self.outcomes(cl_led["net"], cq, bool(cl_led["void_adds"]), bool(cl_led["void_removes"]))
            res["claimant_verdict"] = self.verdict_of(cposs)
            res["claimant_net"] = cl_led["net"]
            order = ["REVERSES", "FALLS_SHORT", "HOLDS"]
            best = lambda p: max(order.index(x) for x in p)
            if best(cposs) > best(poss) or (len(cposs) == 1 and len(poss) > 1 and cposs[0] == "HOLDS"):
                self.flag("EXTERNALIZED", claim["id"],
                          "claimant count reaches %s; whole boundary %s" % ("/".join(cposs), "/".join(poss)))
            flips = []
            for row in led["void_adds"]:
                for name, thr in (("to REVERSES", led["net"].lo), ("below the claim", led["net"].lo - cq.lo)):
                    finite_number(thr, "flip threshold for %s" % row["id"])
                    if thr <= 0:
                        continue
                    f = self.flip(row["line"], thr) if "calc" in row["line"] else None
                    flips.append({"line": row["id"], "goal": name, "line_value": thr, "var_flip": f})
            for row in led["void_removes"]:
                for name, thr in (("to non-negative", -led["net"].hi), ("up to the claim", cq.lo - led["net"].hi)):
                    finite_number(thr, "flip threshold for %s" % row["id"])
                    if thr <= 0:
                        continue
                    f = self.flip(row["line"], thr) if "calc" in row["line"] else None
                    flips.append({"line": row["id"], "goal": name, "line_value": thr, "var_flip": f})
            res["flips"] = flips
        ch = self.chain(claim.get("terminal"))
        res["chain"] = ch
        res["overall"] = self.overall(res["ledger_verdict"], ch["verdict"])
        if gate or res["ledger_verdict"] == "NOT_A_GAIN_CLAIM":
            # the chain is still worked (its node gaps print), but its verdict word is not shown: a reader who sees
            # HOLDS anywhere on a money or no-gain case reads it as a pass (Grok NOTE-2 B-CHAIN)
            ch["evidence_verdict"] = ch["verdict"]
            ch["verdict"] = "NOT_SCORED"
            ch["not_scored_because"] = res["ledger_verdict"]
        if m.get("kind") != "energy" and not cq.void and not gate:
            res["energy_price"] = self.energy_price(m.get("fu"), cq, led, claim["id"])
        return res

    def energy_price(self, fu, cq, led, cid=None):
        """known-lines energy added per unit of the measurand the claim removes (an exchange rate, not a verdict)."""
        for k, v in self.measurands.items():
            if v.get("kind") == "energy" and v.get("fu") == fu:
                e = self.ledger(k, serves=cid)
                cost = q_add(e["adds"], e["removes"], -1)
                gain = led["removes"]
                if gain.lo <= 0:
                    return {"measurand": k, "note": "no known removal to price against"}
                price = q_div(cost, gain)
                return {"measurand": k, "price": price, "open_adds": [r["id"] for r in e["void_adds"]],
                        "open_removes": [r["id"] for r in e["void_removes"]]}
        return None

    @staticmethod
    def overall(lv, cv):
        if lv in ("NOT_A_GAIN_CLAIM", "NOT_PHYSICAL", "UNIT_AMBIGUOUS", "UNIT_UNMAPPED", "UNIT_UNCONFIRMED",
                  "UNIT_MISMATCH"):
            return lv
        if lv in ("REVERSES", "FALLS_SHORT"):
            return lv
        if cv in ("UNGROUNDED", "CONTRADICTED"):
            return cv
        if lv == "HOLDS" and cv in ("HOLDS", "NO_CHAIN"):
            return "HOLDS"
        if lv == "HOLDS" and cv == "BORROWS":
            return "HOLDS_INSIDE_DEMONSTRATED_SCOPE_ONLY"
        if cv in ("BORROWS", "UNMEASURED"):
            return "UNRESOLVED (chain %s)" % cv
        return "UNRESOLVED"


# ------------------------------------------------------------------------------------------- report
def fmt(x):
    if x is None:
        return "VOID"
    if x in (INF, -INF):
        return "%sinf" % ("-" if x < 0 else "")
    ax = abs(x)
    if ax != 0 and (ax >= 1e5 or ax < 1e-2):
        return "%.3g" % x
    return "%.4g" % x


def fq(q):
    if q.void:
        return "VOID"
    if q.lo == q.hi:
        return fmt(q.lo)
    return "[%s, %s]" % (fmt(q.lo), fmt(q.hi))


def report(out):
    L = []
    L.append("FIX-CLAIM AUDIT  %s  scenario=%s" % (out["case"], out["scenario"]))
    L.append("fix            %s" % out["fix"])
    L.append("unit           %s" % out["functional_unit"])
    L.append("tolerances     terminal %.2f · chain %.2f per node (PROPOSED defaults, inverse knowledge tree)"
             % (out["tolerances"]["terminal_tol"], out["tolerances"]["chain_tol"]))
    for c in out["claims"]:
        L.append("")
        L.append("CLAIM %s  [%s %s]" % (c["id"], c["measurand"], c["unit"]))
        L.append("  says         %s" % c["text"])
        L.append("  claimed      %s" % fq(c["claim"]))
        led = c["ledger"]
        for r in led["rows"]:
            mark = "+" if r["effect"] == "removes" else "-"
            cl = "" if r["claimant_counts"] else "  (outside claimant count)"
            vv = ("  VOID: " + ", ".join(r["void_vars"])) if r["q"].void else ""
            L.append("  %s %-10s %-12s %-18s %-26s %s%s%s" % (mark, r["stage"], r["flow"], r["id"], fq(r["q"]),
                                                          r["rests_on"], vv, cl))
            if r["at"]:
                L.append("      at: %s" % r["at"])
        L.append("  known gain   %s   known cost %s   known net %s" % (fq(led["removes"]), fq(led["adds"]), fq(led["net"])))
        L.append("  open         %d VOID adds (can only lower net) · %d VOID removes (can only raise net)"
                 % (len(led["void_adds"]), len(led["void_removes"])))
        L.append("  possible     %s" % " · ".join(c["possible"]))
        L.append("  LEDGER       %s" % c["ledger_verdict"])
        if c.get("unit_gate"):
            L.append("  unit gate    %s" % c["unit_gate"])
        if c.get("unit_mapped"):
            L.append("  unit map     %s (the case's own mapping; the verdict rests on it, the tool did not check it)"
                     % "; ".join("%s = %s" % kv for kv in sorted(c["unit_mapped"].items())))
        if "claimant_net" in c:
            L.append("  claimant     net %s -> %s" % (fq(c["claimant_net"]), c["claimant_verdict"]))
        for f in c.get("flips", []):
            s = "  flip         %s %s: line would need %s %s" % (f["line"], f["goal"], fmt(f["line_value"]), c["unit"])
            if f["var_flip"]:
                v = f["var_flip"]
                s += "  = %s %s %s %s (other VOIDs at zero, constants at midpoints)" % (
                    v["variable"], v["direction"], fmt(v["value"]), v["unit"])
            L.append(s)
        if c.get("energy_price"):
            ep = c["energy_price"]
            if "price" in ep:
                L.append("  energy price %s %s (known energy lines serving this claim; "
                         "open adds %d, open removes %d)"
                         % (fq(ep["price"]), unit_str(ep["price"].unit), len(ep["open_adds"]), len(ep["open_removes"])))
        ch = c["chain"]
        shown = ch["verdict"] if ch["verdict"] != "NOT_SCORED" else "NOT_SCORED (%s)" % ch["not_scored_because"]
        L.append("  CHAIN        %s   terminal gap %s   spend %s over %d nodes"
                 % (shown, fmt(ch["terminal_gap"]), fmt(ch["spend"]), len(ch["nodes"])))
        for nid in ch["nodes"]:
            p = ch["per_node"][nid]
            det = "; ".join("%s: %s" % kv for kv in p["detail"].items())
            L.append("    %-22s gap %-5s %s  %s" % (nid, fmt(p["gap"]) + ("" if p["complete"] else "?"), p["tag"], det))
        if ch["missing"]:
            L.append("    MISSING    %s  <- not in the case" % ", ".join(ch["missing"]))
        if ch["contradicted"]:
            L.append("    CONTRADICTED %s" % ", ".join(ch["contradicted"]))
        L.append("  OVERALL      %s" % c["overall"])
    for e in out["energy"]:
        if any(c["measurand"] == e["measurand"] for c in out["claims"]):
            continue
        led = e["ledger"]
        L.append("")
        L.append("%s LEDGER %s [%s] (no claim on it; counted so nothing moves unseen)"
                 % (e["kind"].upper() or "OTHER", e["measurand"], e["unit"]))
        for r in led["rows"]:
            mark = "+" if r["effect"] == "removes" else "-"
            vv = ("  VOID: " + ", ".join(r["void_vars"])) if r["q"].void else ""
            L.append("  %s %-10s %-12s %-18s %-26s %s%s" % (mark, r["stage"], r["flow"], r["id"], fq(r["q"]),
                                                        r["rests_on"], vv))
            if r["at"]:
                L.append("      at: %s" % r["at"])
        L.append("  known removed %s   known added %s   open adds %d · open removes %d"
                 % (fq(led["removes"]), fq(led["adds"]), len(led["void_adds"]), len(led["void_removes"])))
    L.append("")
    L.append("BOUNDARY       " + " · ".join("%s %d" % (s, len(ids)) for s, ids in out["boundary"].items()))
    L.append("VOID variables (%d), named, kept open:" % len(out["void_vars"]))
    for k, v in out["void_vars"].items():
        L.append("  %-30s [%s]  look: %s" % (k, v["unit"], v["where_to_look"]))
    if out["unchecked"]:
        L.append("UNCHECKED (page not read this pass): %s" % ", ".join(out["unchecked"]))
    if out["flags"]:
        L.append("FLAGS")
        for code, where, det in out["flags"]:
            L.append("  %-26s %-24s %s" % (code, where, det))
    else:
        L.append("FLAGS          none")
    return "\n".join(L)


def to_jsonable(x):
    if isinstance(x, Q):
        return {"lo": x.lo, "hi": x.hi, "unit": unit_str(x.unit), "void": x.void}
    if isinstance(x, dict):
        return {k: to_jsonable(v) for k, v in x.items() if k != "line"}
    if isinstance(x, (list, tuple)):
        return [to_jsonable(v) for v in x]
    if isinstance(x, float) and math.isinf(x):
        return str(x)
    return x


def audit(case, scenario=None):
    return Audit(case, scenario).run()


def main(argv):
    ap = argparse.ArgumentParser(description="fix-claim audit: does a proposed fix do what it claims?")
    ap.add_argument("case", help="case JSON")
    ap.add_argument("--scenario", help="scenario name; default runs the base case and every scenario")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    with open(a.case, encoding="utf-8") as f:
        case = json.load(f)
    names = [a.scenario] if a.scenario else [None] + list(case.get("scenarios", {}))
    if not a.scenario and case.get("scenarios") and case.get("base_is_scenario") is False:
        names = list(case["scenarios"])
    outs = [audit(case, n) for n in names]
    if a.json:
        print(json.dumps(to_jsonable(outs), indent=1))
    else:
        print(("\n\n" + "=" * 100 + "\n\n").join(report(o) for o in outs))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
