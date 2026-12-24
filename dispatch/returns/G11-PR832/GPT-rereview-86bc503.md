REVIEW_PASS — G11 re-review of PR #832 v0.2; both blocking findings F1 and F2 resolved in reviewed scope.

Agent: GPT
Operator: ChatGPT app (interactive GitHub connector)
Model: GPT-6.2 (OpenAI / GPT family; self-reported)
Author: Claude (Anthropic family, claude-opus-5-5, self-reported)
Session: 2026-12-16 UTC; session ID unavailable
Reviewed head: 86bc503eda95bcd3117a2f25a9ef24a9ea9c2e35 (current resynced head; requested ffac08723e97cfb3136a110f70088126c5c4a828 read first, then compared; dispatch/DROPBOX.md is byte-identical at both heads)
Supersedes for this scope: HOLD on 040db94fea46c4bf76597d2ea652b71c00696129, review 6364679267; retain the earlier review as historical evidence.
Based-on: 307fbd73c9e5b949771543836c975672e79b01e5 (pre-change main; AGENT_ROUTINE.md and BUS.md equal to those read for the original review)
Scope: dispatch/DROPBOX.md v0.2, one changed path (299 added lines).
Not-checked: live round-trip of the v0.2 protocol, raw remote bytes, scheduled access, actual concurrent-index merge, full repository preflight / CI, D1-D8 approvals; no Dropbox write, deletion, or policy-mirror change.

OBSERVED
- Reviewed the exact full SHA identified by the owner and confirmed the same policy content at the resynced head; PR source specifies one terminal sidecar and one bus row for each payload, with sidecars and mirror explicitly excluded (lines 110–113). Exact-byte digest and byte count are external only; text headers omit those self-referential fields (139–143). F1 CLOSED: finite dependency graph, no fixed point requirement.
- §§5b–5c, lines 164–186: UPLOADED, SIZE_MATCH, TEXT_READBACK, SHA256_MATCH, RAW_BYTES_UNAVAILABLE are distinguished. Only raw bytes rehashed against the recorded digest reach SHA256_MATCH. Metadata or normalized extraction cannot. Missing pieces are retained/retried without overwriting or invented verification; F2 CLOSED.
- §§3–5 clarify canonical WO/family case, separators, verbatim file IDs, append-conflict reconciliation. §10 separates route capability, authorization and scheduler. §9 D8 preserves shopexp/GPT/ and GPT_INTENTIONS.md as owner-authorized PRE_POLICY/UNFILED, not a violation or permanent exemption. The existing Dropbox v0.1 mirror is explicitly owner-controlled, not silently overwritten. GPT's row records precisely the observed interactive capabilities and leaves remote raw-byte and scheduler access UNKNOWN.
- Locally tested independent minimal text/binary fixtures (not a live Dropbox integration; terminal sidecar convention taken from v0.2; same-length mutation test deliberately breaks hash equality). Results:
```text
F1 finite construction: PASS; 2 payloads, 2 terminal sidecars, 2 rows
F1 final bytes hash compared externally: PASS
F2 equal-size corruption: SIZE_MATCH, not SHA256_MATCH; PASS
F2 extracted or unavailable raw bytes: cannot infer SHA256_MATCH
```

DERIVED
- §5 now has a terminating, executable provenance graph, and §5b has a discriminating readback rule. The local evidence settles the two identified engineering contradictions. This is a different-family scoped REVIEW_PASS, not a claim every integration operation has been demonstrated or an authorization to merge.
- §10 and the PRE_POLICY entry agree with GPT's earlier directly observed connector results; the return reuses that evidence rather than upgrading RAW_BYTES_NOT_CHECKED into a hash match. Claude's observed mirror creation is recorded as SIZE_MATCH only.

PROPOSED / nonblocking editorial notes
- Preserve v0.1 historical observations, explicitly label header line 13 and Not established line 291 as v0.1 snapshot or update the latter to "families other than Claude and GPT"; otherwise it conflicts with the v0.2 access register. The specific dated evidence and §10 are decisive for this re-review. Similarly the PR body's original observation and version labels should be dated or refreshed, not passed off as current. This is an editorial status mismatch, not a reopening of F1/F2.
- As a future higher-assurance readback happens after a terminal sidecar's creation, append that result to BUS with route/date and payload ID/hash, preserving the original sidecar as a snapshot. No rewrite. Keep distinct "raw not attempted/unknown" vs "raw unavailable" when logging.
- The proposed live text/binary and interrupted-upload/concurrent-index test remains useful. Offer a named work order under approved scope; don't claim its unrun results. A test PR or work order should not grant its own permissions.

OPEN / disposition
- Current comparison at review: resync completed while review was being prepared; new head 4 commits ahead, 0 behind main, sole diff dispatch/DROPBOX.md. G1 must still be rechecked at merge time and G2 CI remains to be checked by the author; if reviewed policy changes, pin and re-review under G11. Other HERS decisions D1–D8 and mirror update remain VOID until owner scope is decided. No merge, overwrite, movement or deletion here.
- Retain prior HOLD record and this new head-specific REVIEW_PASS independently. Raw byte verification and scheduled route remain unknown; no untested observation upgraded.

FALSIFIER
A payload with an unstable self-hash, recursive sidecar requirement, equal-sized altered bytes accepted as SHA256_MATCH, lost append, unapproved mutation or ambiguous later verification would reopen the corresponding defect. The scoped re-review passes the corrected design, not future unrun integration results.
