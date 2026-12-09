# scite inventory — citations near an unverified marker, all JinnZ2 public repos

Built 2026-12-08 ~22:00 CST by Claude Opus 5.5 (Claude Code session 01BSBFWGSZicugWjurj5DMGa). CC0.
Purpose: a work list for GPT's scite access (1-year pro plan). Order: dispatch/orders/WO-SCITE2.md.

## What was scanned

- 105 public, non-fork repos, `git clone --depth 1`, default branch; heads in repo_heads.txt.
- Text files (.md .txt .py .json .jsonl .yaml .yml .tex .rst .csv), under 3 MB, .git skipped.
- `python3 -I scan.py <dir with clones> <out prefix>` reproduces it.

## Rule (lexical, stated)

A hit = a citation pattern on a line (DOI, arXiv id, "X et al. YEAR", "Author (YEAR)", journal + year)
AND a status marker on that line or within 3 lines (UNVERIFIED, UNREACHABLE, NOT_FOUND, NOT_LOCATED,
NOT_CHECKED, CARRIED, egress, unconfirmed, not verified, [NC], ...).
Misses: paraphrased status, citations without one of those shapes. Over-fires: a marker near an
unrelated citation, a citation already verified on a nearby line. So a row is a candidate, not a finding.

## Counts

- occurrences.tsv: 678 rows (repo, file, line, pattern kind, nearest status, cited string).
- citations.tsv: 505 distinct citations (arXiv 196, DOI 84, name-year 225), ids S001-S505, sorted by
  number of occurrences; each lists the repos, statuses seen and first location.
- Top repos by occurrences: Simulators 197, Geometric-manifold- 106, simulation 88, study-aperture 61,
  Living-Intelligence-Database 42, thermodynamic-accountability-framework 37, JinnZ2 35. 83 repos: 0.
- Many arXiv ids are 2608-2611 (Aug-Nov 2026): past this writer's training horizon; nothing about
  them is known here.
- Overlap: Simulators tools/external_report_audit_okcomputer.md rows are also WO-SCITE1 Part A.

## Not checked

Precision of the rule (a 20-row sample read by eye looked like real citation-near-marker pairs; not
counted). Private repos (3) not scanned.
