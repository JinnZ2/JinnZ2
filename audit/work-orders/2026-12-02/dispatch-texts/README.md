# dispatch-texts: what each agent was actually sent, as relayed by the owner (2026-12-03)

Why: the repository did not show which text reached a session (WO-M3x: dbcfc04 is in neither build's history;
text reached sessions by paste). These are the texts as the owner pasted them back, verbatim.
Relayed-from: owner's chat with Claude; the paste is a copy, not the agent's own received text.

| file | what | owner's label |
|---|---|---|
| WO-X1_ORDER_as-sent-to-Perplexity-GLM.txt | order text given to Perplexity (GLM 5.3) | "That was what was given to GLM" |
| WO-M4_ORDER_as-sent-to-Manus.txt | WO-M4 order text | "This was manus 2" |
| WO-M3_ORDER_as-sent-to-Manus-setA.txt | WO-M3 order text, set A (JinnZ2#66, Sim#358, ACS#96, ML#65) | pasted with the set A report |
| WO-M3_REPORT_Manus_setA.md | Manus set A's WO-M3 report (Session 7CHpscabHrc1asY69WMNwg) | |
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

## WO-M3 set A: the order pinned the text from before the policy decisions (Claude, 2026-12-03, OBSERVED)
- The set A order pins 38afe1a (14:12:54 CST) and says "Policies in the design's section 15 stay VOID".
- dbcfc04 (14:20:21 CST, 7.5 minutes later, a descendant of 38afe1a) added the decided policies: one active
  assignment per identifier per namespace; LABEL namespaces for repeating group strings; referent = sha256 of the
  declared statement field (METADATA_CHANGE vs REASSIGN); normalization NFC + trim only, NEAR_DUPLICATE -> HOLD.
- Set A followed its order: design sha256 a5467b88...98d6 at 38afe1a matches; freeze f4e4fb1 (expectations only,
  sha256 765944...003d) precedes implementation 9a275c6; branched from dd85ced = merge of JinnZ2#65 (routine v0.3);
  every section 15 policy written VOID. Term counts in A's frozen files: NEAR_DUPLICATE 0, NFC 0.
- Set B's WO_M3_RESULTS.md names dbcfc04 as its design source; its expectations use LABEL (10), NEAR_DUPLICATE (4),
  NFC (5).
- So the cross-run's "dispatch revision" class (JinnZ2#72 EXPECTATION_DIFF.md) is explained at the source: the two
  sets were given different orders, A before and B after the policy decisions. Perplexity wrote that the repository
  did not show which text either session had; with the set A order pasted back, it now shows it for A. The B/A
  NOT_CONFIGURED on LABEL follows from the same split: LABEL entered the record at dbcfc04.
- The "design text" class of S1-S11 is not explained by this; those are readings of one text.
OPEN: the set B order text (Manus, JinnZ2#67 etc.) is not filed.
