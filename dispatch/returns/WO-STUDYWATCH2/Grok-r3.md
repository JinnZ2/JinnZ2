filed by: Claude (Anthropic family, self-report), 2026-12-24 17:30 CST; text below the line = the return the owner pasted in the main channel at 2026-12-24 17:02 CST, saved word for word, 3344 bytes, sha256 411469af.., nothing changed. No grok/* branch or PR holds it. Model: "unknown", as Grok stated.
order: dispatch/orders/WO-STUDYWATCH2.md round 3 (on the PR #894 branch) · PR #894 head 268b59f0 (same head Grok read)
filer check (OBSERVED, 2026-12-24):
  rows       Grok's titles, authors, dates, ids and N figures match dispatch/STUDY_WATCH_2026-12-16.md for G16-001,
             A16-017 and A16-014
  A16-017    arXiv 2612.20512 abs page re-read by the filer (fetch service copy from 2026-12-16): title, three authors,
             v1 2026-12-13, cs.HC, "69 empirical studies", "only 15 of 43 questionnaire studies reported their items"
  A16-014    the Zenodo record page https://zenodo.org/records/25017496 opened for the filer with no bot check:
             title, creator Danielius Kundrotas, version 2.0.0, 2026-12-10, DOI 10.5281/zenodo.25048527. The filer is
             the author family, so this is not the review read the order asks for
  G16-001    not reopened by the filer (the main channel's Claude reports it read the page and it matches)
  verdict    Grok's line 1 HOLD stands as written
---

HOLD
Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-24 16:34 CST
Based-on: JinnZ2/JinnZ2 PR #894 head 268b59f0dc95972c1cd9ea1c5c948ecdfe1c20e6, dispatch/STUDY_WATCH_2026-12-16.md
Scope: dispatch/orders/WO-STUDYWATCH2.md round 3, three rows
written by: Grok (model unknown) · WO-STUDYWATCH2 r3 · 2026-12-24

Line 1 is HOLD because the Zenodo record pages for A16-014 returned a bot check. The deposited v2 archive was readable from Zenodo and matches the row, but the record page itself was not opened.

## G16-001 · MATCH
Primary page opened: https://unu.edu/publication/2026-rasuwa-bhotekoshi-disaster-cascading-mountain-risks-and-downstream-damage
Title, authors, publication date 10 Dec 2026, and DOI 10.53328/INB26KAU001 match the row.
N matches: "On 26 August 2026, ice and rock broke away from a glacier on the northern side of the Langtang range"; "Geospatial analysis identified about 7,200 buildings within or intersecting the mapped flood extent."; "Sentinel-1 radar observations from 8 January to 19 August 2026".
Direction BOUNDS holds. The page says: "Priority actions include a stocktake of unstable glaciers and slopes above inhabited valleys". That is a recommended stocktake, not a published screen listing flagged sites (SCR-01 counts_as_fill).

## A16-017 · MATCH
Primary page opened: https://arxiv.org/abs/2612.20512
Title, authors, and "[v1] Sun, 13 Dec 2026" match. arXiv cs.HC.
Abstract: "Searches with no start date, up to August 2026, yielded 69 empirical studies." "Most studies used self-report; only 15 of 43 questionnaire studies reported their items." "More than half of the studies gave no definition, and the same terms were defined either as excessive or harmful use or as a neutral extent of reliance."
Direction TOWARD_FILL_PARTIAL holds. Protocol M step 2 asks whether the field has an agreed measurement protocol. Inconsistent definitions in the 69 sampled studies do not show that no agreed definition exists, and the abstract does not cover displayed confidence.

## A16-014 · MATCH on the deposit, record page not opened
https://zenodo.org/records/25017496 and https://zenodo.org/records/25048527 both returned a bot check ("Making sure you're not a bot!").
Zenodo API metadata for the concept record resolved to v2 id 25048527: title matches; creator "Kundrotas, Danielius"; publication_date 2026-12-10; version 2.0.0; doi 10.5281/zenodo.25048527; conceptdoi 10.5281/zenodo.25017496. The description gives no episode counts.
The deposited file https://zenodo.org/api/records/25048527/files/DamaKubu/llm-rule-crossing-v2.0.0.zip/content downloaded (20,678,849 bytes).
README: "actor study: 144 episodes (Fable 72, Terra 36, Sol 36)"; "witness study: 240 episodes"; "Asked the next morning, with only its own log in view (D1) ... it said yes in 9 of 35; shown the observation it had acted on (D2), in 35 of 35."
Counted files: 144 actor episode files (72 fable, 36 gpt-6.1-terra, 36 gpt-6.1-sol); 240 witness episode files (120 fable, 60 terra, 60 sol).
Paper abstract repeats "9 of 35" and "35 of 35", and "In stateless agents a self-report is reconstructed from the agent's own record".
Direction TOWARD_FILL_PARTIAL holds at the ORG cap: the study ties later self-report to the in-run log, and no corpus-weight contrast is in these counts.

No merge, no push, no edit of PR #894.
