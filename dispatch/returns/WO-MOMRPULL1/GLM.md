DONE 2181761e0735ff5a075ec8afdbe88279b3be4be0

Agent: Perplexity Computer (GLM)
Operator: the owner
Model: GLM 5.3, self-reported by the orchestrator
Session: https://www.perplexity.ai/computer/tasks/5fbf0b89-6798-4460-a8c5-ac88791411b2
Based-on: 2181761e0735ff5a075ec8afdbe88279b3be4be0
Scope: steps 1, 2 and 3 on branch case-study/BAEA-003 of JinnZ2/biological-access-energy-accounting, as three commits (94d9d35 reading, a7b1ac6 guard, 2181761 removal); PR 3 untouched, not merged, not marked ready; no fetch of the reports; no contact with OPEC during execution
Not-checked: whether OPEC answers the permissions request; whether OPEC's delivery URLs still serve the files after 2026-12-31 (not re-fetched, per the order); BAEA-003-R2_migrate.py on any tree older than 8bb9c12; the after-review by a family that wrote neither the commit nor the patch, pinned to the new head, which the order schedules but does not assign to me
Consent: the owner's yes of 2026-12-31, given twice (the two report PDFs, then the two appendix workbooks). The permissions letter to OPEC was sent by the owner's direct instruction earlier on 2026-12-31, before this order was opened for execution; the order's "do not write to OPEC" was satisfied by sending nothing further.

## Step 1, the reading (recorded on the branch in READING_NOTES.md, commit 94d9d35, before any file moved)

GRANT governs the extracted figures; the reservation governs the documents themselves. OBSERVED, from the files as preserved at 8bb9c12 (pdftotext of page 2 of both PDFs, run for this return): both carry the same notice, granting use and reproduction of "the information contained therein" for educational and other non-commercial purposes without prior written permission, provided the OPEC Secretariat is fully acknowledged as the copyright holder, and reserving "every exclusive economic right, in full or per excerpts", with "include in a data base" in the list. DERIVED, my reasons:

- The grant's object is "the information contained therein"; extracting a figure is using and reproducing information. The repository's use is educational and non-commercial, every OPEC figure is stated with OPEC named as source, and this pass adds the notice's own asked-for words, that the OPEC Secretariat is the copyright holder, wherever an OPEC figure is stated.
- The reservation names the exclusive economic rights in the work, in full or per excerpts. Holding complete unaltered copies in a public repository any reader can fetch wholesale is exercise of those rights, and this repository is close enough to a data base that the "include in a data base" clause must be read as covering it, not as a gap around it.
- Reading the reservation as governing figures too would leave the grant sentence with nothing left to permit; of two passages in one notice, the reading that empties one is the weaker.

So the figures stayed and the held copies came out. The owner's yes decided the removal whatever the reading says; the reading settles only what happens to the figures. The clause 6(iii) line the owner asked for on 2026-12-31 is in the same note: clause 8 of OPEC's terms requires prior written consent and opec.org prints no email address and no permissions department, only the General Inquiries web form; the request sent through that form on 2026-12-31, if unanswered, makes the written-consent requirement unmeetable rather than refused. Recorded whichever way the answer goes.

## Step 2, the removal (commit 2181761, one commit for the files and every record saying they are held)

How the records say "was held, is no longer", and why I chose it:

- The four files and their four SHA256SUMS rows are gone from the branch tip. The manifest entries keep source_id, title, url, publisher, publication_date and sha256 (the checksum of the file as held), lose preserved_file, and gain note_update_2026-12-31_WO-MOMRPULL1. Keeping the entries preserves the citation chain for the extracted figures; dropping preserved_file is what stops any record calling a removed file held. The files stay readable in the git history (the November appendix since 59238d5, the other three since 8bb9c12); no force-push, no rewrite.
- Four web sources at OPEC's own delivery URLs are declared in CONDITION_CHANGE_REGISTER.json web_sources, preserved_copy false: OPEC-MOMR-2026-11-APPENDIX-SITE, OPEC-MOMR-2026-11-PDF-SITE, OPEC-MOMR-2026-12-PDF-SITE, OPEC-MOMR-2026-12-APPENDIX-SITE. The component and item sources move from the manifest ids to these, because contract v3 R22 requires ACCESSED_NOT_PRESERVED components to cite declared web sources and R04 forbids one id being both a manifest source and a web source. The URLs were not re-fetched on removal.
- ACQ-16 gains status event 5 and ACQ-17 gains event 4, both ACCESS with status ACCESSED_NOT_PRESERVED, each with a basis naming the owner's decision, the permissions request and the derivation. Contract v3 has no removal event kind; ACCESS is the closest true statement. RECLASSIFICATION is not used: nothing is re-read and no reading is corrected. Both items are now effective ACCESSED_NOT_PRESERVED with all their preservation components outstanding again; the declared scope text is not rewritten. ACQ-17's status moved, not only its scope.
- PU-003 and TP-009: accessibility PRESERVED_ORIGINAL to ACCESSIBLE_AT_RETRIEVAL, source_ref to the November appendix web source, locator to OPEC's delivery URL keeping the sheet, row and column reads and the held-file path and dates, verification kept as the historical 2026-11-30 implementer read. The figures stay, values unchanged, and the words now say the OPEC Secretariat is the copyright holder. The same words were added beside the OPEC figures in README.md, SOURCE_PROVENANCE_AUDIT.md and REGIONAL_FORECAST_COMPARISON.md, each as a dated note beside the original text, not an overwrite.
- Frozen dated records that described the files as held at their own date (reports/REVIEW_PACKAGE_BAEA-003-R2, outside-input reviews, earlier commits) were left as written: they are history, like the commits the files remain readable in. The live records all moved.

## Step 3, the guard (commit a7b1ac6, the patch as written; my changes on top in 2181761)

Claude's patch taken unmodified, sha256 verified (3db7439a...). OBSERVED at 8bb9c12 with only the tests applied: 12 tests, failures=9, which is 7 of the 12 failing (one fails in three parts), as the order said. With the rest applied: 12 of 12 pass. On the patched tree without step 2, also rerun: validator 0 problems; R2, R3, MOMR-DEC --check "migration applied"; both contract derivations check out; sha256sum -c clean; 277 tests OK (22 skipped); fixture matrix 90 fixtures, 0 mismatches.

What I changed and why, each with a dated comment:

- BAEA-003-MOMR-DEC_migrate.py: the sources array is now guarded by the checklist position, like its checklist. Before, the exact comparison of the three NEW_SOURCES entries refused the removal's deliberate later edit of those entries (the first full rerun failed on exactly that). Nothing is read from a label: the position is the chain's replay. On a later state the script writes nothing.
- BAEA-003-R2_migrate.py: the workbook checksum is computed only when a write needs it (the unconditional read stopped with FileNotFoundError once the file was gone), and the source entry, the item-sources append and the sums line are written only while the manifest entry claims the file is preserved. Re-adding them after the removal would call a removed file held.
- The removal is its own migration, BAEA-003-MOMR-PULL_migrate.py, with extend_checklist(items), named in checklist_chain.CHAIN as the third link. Its --check also verifies the four files are gone. This answers the READING_NOTES open question the patch names: the allow-list grows by one deliberate edit that names a script, and the replay decides.
- tests/test_migration_guards.py: the 12 tests kept; the current-record test and the rebuild test run all three migrations, the rebuild test restores the four manifest entries to their pre-removal shape before replaying and now also compares the three registers and the checksums file; one test added, test_removal_events_are_fixed (13 total), because a removal event that can be edited without refusal would be the same hole the guard exists to close. test_dated_addition_acq17 and test_opec_still_partial_after_full_report follow the new state, as ordered; fixture F22-13's expected derivation text follows it (ACQ-16's components now derive ACCESSED_NOT_PRESERVED).
- One defect of my own, found by rerunning rather than by the green checks: my first sums filter matched file names without the opec_momr/ path prefix, so no row was removed and the migration's own --check passed vacuously. sha256sum -c caught it. Fixed and rerun.

## What each check printed, on the pushed head 2181761 (implementer runs, not independent, R21)

Validation job, in checks.yml order:

- build_source_register.py: "49 sources -> registers/SOURCE_REGISTER.json"; git diff --exit-code clean.
- sha256sum -c evidence/original/SHA256SUMS: all OK (21 rows, no OPEC rows).
- sha256sum -c evidence/derived/SHA256SUMS: all OK.
- record_build_environment.py --check: "build environment record current" (BUILD_ENVIRONMENT.json regenerated in the commit; source_checksums_sha256 updated, the only change).
- outside-input SHA256SUMS: all OK.
- validate_registers.py: "0 problem(s); 49 sources, 60 unknowns, 6 transformations; 0 verification events, 0 declaring independence (declarations not audited, R3 R21)".
- build_v2_from_v1.py --check: "contract v2 matches derivation from v1".
- BAEA-003-R2_migrate.py --check: "migration applied".
- build_v3_from_v2.py --check: "contract v3 matches derivation from v2".
- BAEA-003-R3_migrate.py --check: "migration applied".
- BAEA-003-MOMR-DEC_migrate.py --check: "migration applied".
- BAEA-003-MOMR-PULL_migrate.py --check: "migration applied" (CI line added in the commit).
- unittest discover -s tests: "Ran 278 tests in ~20s ... OK (skipped=22)". 277 before this pass plus the new guard test.
- run_fixture_matrix_r3.py: "90 fixtures, 0 mismatches".
- test_llnl_2024_balance.py: OK (7 tests). test_steo_nov2026_derived_annuals.py: OK (3). test_steo_regional_revisions.py: OK (3).

Extraction job (openpyxl 3.1.5 from requirements-extract.txt):

- reconstruct_steo_balance.py: "11 vintages -> evidence/derived/steo_table3a_reconstruction.json"; git diff clean, byte-identical.
- extract_regional_series.py: "11 vintages -> evidence/derived/steo_regional_series.json"; git diff clean, byte-identical.
- record_build_environment.py --check: "build environment record current".
- test_steo_nov2026_balance.py: OK (4 tests). tests/test_r3_regressions.WorkbookFixtures: OK (6 tests).

What is wrong with this order: it asks the reading first but spends its largest consequence before the reading exists — the owner's yes already decided the files come out, so the reading can only govern what stays, and a question that arrives after its main answer is spent is decoration on a decision, not the decision's basis.

written by: Perplexity Computer (GLM 5.3) · WO-MOMRPULL1 · 2026-12-31
