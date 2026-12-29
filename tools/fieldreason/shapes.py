"""shapes.py - one way to read a record that may have any shape, shared by the fieldreason tools.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason shape check · 2026-12-29 · co-authored, CC0

Why one file: numeric.py closed the hole for a number; the same hole stood one level up. A list entry that is not a
record, a record without the key that names it, or text where a list was expected raised out of nearly every tool
(Kimi WO-REVIEW981 note 8, K3). Worse than the crash: a yes/no slot filled with the word "no" was read as a yes, so the
tool printed a clean answer with nothing said (found by Claude in the sweep that followed). A crash stops the work; that
one reads as sound.

RULE (DERIVED)
  an entry that can't be read keeps its place in the list, as a record with nothing filled in. Every tool here already
  reads an empty slot as unknown, so an unreadable entry can hold a verdict back and can never help one through.
  What could not be read is said, with the value as given.
"""
from typing import List, Optional

import numeric as nu


def is_text(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def as_list(v) -> list:
    """One value where a list was expected is one entry (a text is not its letters)."""
    return [] if v is None else list(v) if isinstance(v, (list, tuple)) else [v]


def records(v, field: str, *labels) -> tuple:
    """(records, problems). Same length and order as v; labels are the keys that must hold text for the tool to name the
    entry. A label that is missing or not text gets a stand-in such as "promises[2] (no promise)"; the input is not changed."""
    problems = [f"{field}: not given"] if v is None else []
    out = []
    for i, r in enumerate(as_list(v)):
        if not isinstance(r, dict):
            problems.append(f"{field}[{i}] is not a record: {nu.show(r)}")
            out.append({k: f"{field}[{i}] (not a record)" for k in labels})
            continue
        r = dict(r)
        for k in labels:
            if not is_text(r.get(k)):
                problems.append(f"{field}[{i}]: '{k}' is not text: {nu.show(r.get(k))}")
                r[k] = f"{field}[{i}] (no {k})"
        out.append(r)
    return out, problems


def yes_no(v, name: str, problems: list) -> Optional[bool]:
    """True, False, or None for unknown. Anything else ("no", 1, []) is unknown too, and is said in problems."""
    if v is None or isinstance(v, bool):
        return v
    problems.append(f"{name} is not true, false or null: {nu.show(v)}")
    return None


def one_of(v, allowed, name: str, problems: list) -> Optional[str]:
    """v when it is one of the allowed words, else None; a value that is there but not allowed is said in problems."""
    if v is None or (isinstance(v, str) and v in allowed):
        return v
    problems.append(f"{name} is not one of {', '.join(allowed)}: {nu.show(v)}")
    return None


def texts(v) -> tuple:
    """(texts, what can't be read) for a field that takes one text or a list of texts."""
    v = as_list(v)
    return [x for x in v if isinstance(x, str)], [x for x in v if not isinstance(x, str)]


def noted(result: dict, problems: List[str]) -> dict:
    """result with a "problems" list when something in the input could not be read; unchanged when all of it could."""
    return {**result, "problems": problems} if problems else result
