"""numeric.py - one test for "is this a number I can do arithmetic with", shared by the fieldreason tools.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason numeric check · 2026-12-23 · co-authored, CC0

Why one file: the same hole kept coming back tool by tool (GPT WO-REVIEW981 breaks 1 and 5, Gemini note 4, GPT note 5).
JSON can carry an integer far past what a float holds, and math.isfinite raises on it instead of answering.
"""
import math
from typing import Optional

BIGGEST = 1e300  # headroom, so a sum or difference of two accepted numbers stays finite


def show(v) -> str:
    """The raw value as text for a VOID line, whole: a line cut short loses what was given (Vibe WO-REVIEW981 note 7).
    Never raises: repr of a very long int does, so that one is written in hex, which has no length limit."""
    try:
        return repr(v)
    except (ValueError, RecursionError):
        return hex(v) if isinstance(v, int) else f"<{type(v).__name__}, cannot be printed>"


def given(v):
    """v itself, for a "rejected" list. Only an int too long to print is turned into text (hex, whole), so that the
    result can still be written out as JSON."""
    try:
        repr(v)
    except ValueError:
        return show(v)
    except RecursionError:
        pass
    return v


def shown(x, places: int = 3) -> float:
    """x rounded for reading. A value that is not zero never reads as zero: it keeps 3 significant digits instead."""
    r = round(x, places)
    return r if r or not x else float(f"{x:.3g}")


def problem(v) -> Optional[str]:
    """None when v is a finite int or float small enough to calculate with, else the reason it is not."""
    if isinstance(v, bool):
        return f"true/false, not a number: {show(v)}"
    if not isinstance(v, (int, float)):
        return f"not an int or float ({type(v).__name__}): {show(v)}"
    if isinstance(v, float) and not math.isfinite(v):
        return f"not finite: {show(v)}"
    if not -BIGGEST <= v <= BIGGEST:
        return f"too large to calculate with: {show(v)}"
    return None


def number(v):
    """v when it is usable, else None (which every tool here reads as VOID)."""
    return None if problem(v) else v


def problems(*named) -> list:
    """named: (name, value, lowest allowed or None). One line per value that cannot be used."""
    out = []
    for name, v, low in named:
        why = problem(v)
        if why:
            out.append(f"{name}: {why}")
        elif low is not None and v < low:
            out.append(f"{name} must be >= {low}, got {show(v)}")
    return out
