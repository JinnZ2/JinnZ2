#!/usr/bin/env python3
"""census_2026-12-16.py -- what multi-family data with a checked answer exists on the bus after 2026-12-06?
written by: Claude (claude-opus-5-5, self-report) · family error correlation · 2026-12-16 · co-authored, CC0
Stdlib only. Counts COVERAGE only (who answered what). It scores no family: no row is marked right or
wrong here. Scoring needs a key, and the bus rule (WO-GAPMAP1 step 4) and the owner rule (BUS.md B7:
no model is put in an experiment without its own say) put scoring behind each family's consent.

  1  reproduce the 2026-12-06 measurement: run tools/family_dependence/measure.py, compare with the
     stored output byte for byte (trailing spaces ignored)
  2  G11 reviews: heads reviewed by two or more families (BUS_LOG REVIEW_PASS / REVIEW_FAIL lines)
  3  NEWSTUDY1-4 VERIFY step: families per order from the return files (locator checked to exist);
     co-answered seeds per family pair, an UPPER BOUND (per-seed coverage and BLOCKED rows not read);
     keyed units = 0 (no truth column exists for these rows)
"""
import itertools
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "dispatch"

# family = the runner's line-1 self-report family; one locator per (order, family)
NEWSTUDY = {
    "NS1": (6, {"Anthropic": "returns/2026-12-10_claude_WO-NEWSTUDY1.md",
                "Meta": "WO-NEWSTUDY1_Luna.md",
                "OpenAI": "returns/WO-NEWSTUDY1-GPT/WO-NEWSTUDY1_GPT.md",
                "Sarvam": "returns/2026-12-10_indus_WO-NEWSTUDY1-2.md",
                "Moonshot": "returns/2026-12-10_kimi_WO-NEWSTUDY1-2.md",
                "xAI": "returns/2026-12-10_grok_WO-NEWSTUDY1-2.md"}),
    "NS2": (5, {"Anthropic": "returns/2026-12-10_claude_WO-NEWSTUDY2.md",
                "Meta": "returns/2026-12-10_luna_WO-NEWSTUDY2.md",
                "OpenAI": "returns/WO-NEWSTUDY2-GPT/WO-NEWSTUDY2_GPT.md",
                "Sarvam": "returns/2026-12-10_indus_WO-NEWSTUDY1-2.md",
                "Moonshot": "returns/2026-12-10_kimi_WO-NEWSTUDY1-2.md",
                "xAI": "returns/2026-12-10_grok_WO-NEWSTUDY1-2.md"}),
    "NS3": (6, {"Anthropic": "returns/2026-12-10_claude_WO-NEWSTUDY3.md",
                "Meta": "returns/2026-12-10_luna_WO-NEWSTUDY3.md",
                "OpenAI": "returns/WO-NEWSTUDY3-GPT/WO-NEWSTUDY3_GPT.md"}),
    "NS4": (6, {"Anthropic": "returns/2026-12-10_claude_WO-NEWSTUDY4.md",
                "Meta": "returns/2026-12-10_luna_WO-NEWSTUDY4.md",
                "Z.ai": "returns/2026-12-10_perplexity_WO-NEWSTUDY4.md",
                "xAI": "returns/2026-12-10_grok45_WO-NEWSTUDY4.md",
                "Sarvam": "returns/2026-12-10_indus_WO-NEWSTUDY4"}),
}
WITHIN = {"xAI NS1-2": ("returns/2026-12-10_grok_WO-NEWSTUDY1-2.md", "returns/2026-12-10_grok45_WO-NEWSTUDY1-2.md"),
          "Sarvam NS1-2": ("returns/2026-12-10_indus_WO-NEWSTUDY1-2", "returns/2026-12-10_indus_WO-NEWSTUDY1-2_run2")}


def norm(t):
    return "\n".join(l.rstrip() for l in t.splitlines()).strip()


def main():
    ok = True
    print("1  reproduce 2026-12-06 (tools/family_dependence/measure.py)")
    run = subprocess.run([sys.executable, "-I", str(ROOT / "tools/family_dependence/measure.py")],
                         capture_output=True, text=True, cwd=ROOT)
    stored = (ROOT / "tools/family_dependence/output_2026-12-06_rerun_from_zips.txt").read_text()
    same = run.returncode == 0 and norm(run.stdout) == norm(stored)
    ok &= same
    print(f"   exit {run.returncode} · matches stored output: {'YES' if same else 'NO'}")

    print("2  G11 reviews: heads reviewed by >= 2 families")
    heads, skipped = {}, 0
    for l in (D / "BUS_LOG.md").read_text().splitlines():
        if "REVIEW_PASS" in l or "REVIEW_FAIL" in l:
            h = re.search(r"(?:head |at |@)([0-9a-f]{7,40})\b", l)
            w = re.search(r"RETURNED (\S+)", l)
            if h and w:
                heads.setdefault(h.group(1)[:8], set()).add(w.group(1))
            else:
                skipped += 1
    multi = {h: sorted(f) for h, f in heads.items() if len(f) > 1}
    print(f"   review lines with a head and a runner: {len(heads)} heads · co-reviewed: {len(multi)} {multi}")
    print(f"   review lines with no parseable head or runner, not counted: {skipped}")

    print("3  NEWSTUDY1-4 VERIFY: coverage, keyed units = 0")
    pair = {}
    for o, (seeds, fams) in NEWSTUDY.items():
        for f, loc in fams.items():
            if not (D / loc).exists():
                ok = False
                print(f"   MISSING locator {o} {f} {loc}")
        print(f"   {o}: {seeds} seeds x {len(fams)} families: {' '.join(sorted(fams))}")
        for a, b in itertools.combinations(sorted(fams), 2):
            pair[(a, b)] = pair.get((a, b), 0) + seeds
    for (a, b), n in sorted(pair.items(), key=lambda x: -x[1]):
        print(f"   {a}-{b}: <= {n} co-answered seeds (x up to 6 fields), keyed 0")
    for k, (x, y) in WITHIN.items():
        ex = (D / x).exists() and (D / y).exists()
        ok &= ex
        print(f"   within-family repeat (run-to-run control, never cross-family): {k} {'present' if ex else 'MISSING'}")
    print("CENSUS", "OK" if ok else "PROBLEMS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
