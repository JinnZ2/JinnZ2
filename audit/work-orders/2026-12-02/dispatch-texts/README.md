# dispatch-texts: what each agent was actually sent, as relayed by the owner (2026-12-03)

Why: the repository did not show which text reached a session (WO-M3x: dbcfc04 is in neither build's history;
text reached sessions by paste). These are the texts as the owner pasted them back, verbatim.
Relayed-from: owner's chat with Claude; the paste is a copy, not the agent's own received text.

| file | what | owner's label |
|---|---|---|
| WO-X1_ORDER_as-sent-to-Perplexity-GLM.txt | order text given to Perplexity (GLM 5.3) | "That was what was given to GLM" |
| WO-M4_ORDER_as-sent-to-Manus.txt | WO-M4 order text | "This was manus 2" |
| WO-M4_REPORT_Manus_PR360.md | Manus's WO-M4 submission report (#360); uploaded twice, byte-identical | "This was given to Manus1" (see OPEN) |

Checks against the repository (Claude, 2026-12-03, OBSERVED):
- WO-M4 order: 12e28aa resolves (14:34 CST, "dispatch WO-M4 (Manus)"); design file there hashes 885a3818...4a51 as
  stated; README there has the "WO-M4" section.
- #360 vs that order: commit 1 d0ba7b6 (author Manus) holds exactly the 7 fixture/expectation files, no code;
  their sha256 equal the report's list at d0ba7b6, 23a3f72 and current head a465cd9 (frozen bytes unchanged
  through WO-M4r and WO-M4b). FIXTURE_MANIFEST.json carries required_spec_fixture_identifiers and
  all_required_fixtures_present (contents not re-checked against WO-G2 sections here).
- WO-X1 order: 0adf5ca resolves. GLM's return names Kimi's file but not the commit or a hash. Kimi's file has one
  version on the branch (a075b28, sha256 feb4ad9f...), so any revision GLM could have read is the same bytes.
- The report's "Supplied bundles" paths are /home/ubuntu/... (the Manus machine); those zips are not in the repo.

Owner's answer (2026-12-03 01:02 CST): the order text for Manus1 is the WO-M4 text, re-pasted; it is
byte-identical to WO-M4_ORDER_as-sent-to-Manus.txt (cmp, no difference). So both Manus sessions received the
same WO-M4 order, and the report is Manus1's return (#360).
OPEN: what Manus 2 produced from it is not identified here (#362 is Perplexity's build, not Manus's).
