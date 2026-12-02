# WO-R1 — study-aperture #36

**NEEDS_USER remains NEEDS_USER.** At the final read on 2026-12-02 at approximately 17:23Z, #36 is OPEN, non-draft and unmerged. GitHub reports CLEAN/MERGEABLE, but the body explicitly says “No merge requested.” There are no issue comments or submitted reviews. Reader completion is not readiness, approval or an owner decision. [1]

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner decision/question | Newer superseding work |
|---|---|---|---|---|---|
| JinnZ2/study-aperture #36 | Adds two verbatim-marked PROPOSED documents: explain → do → compare → questions → route → redo, with all measures VOID and no runs; a slot/tag design note covering DEGRADED, self-reference, class-specific slots, unverified Lojban and oral-transmission tagging. Adds a README listing; no code or Card 07 change. | No named prerequisite PR or stack: base is `main`. The note invokes unpinned design/voice/navigation records; those source claims remain unverified. Draft #29 overlaps README only, not a functional prerequisite. | None identified or declared. | Should study-aperture be the home for these docs-only PROPOSED records, or should they remain held pending another home? No adoption, execution or merge authorization is recorded. | **Scoped no confirmed superseder** in current main `e7b0bb5b9b8956e629427cebe69f49e28b8bcd19`, newer repo PRs #37–#42, or #29's README overlap. #40's continuation contract is different work, not the same change. |

The changes are confirmed from the full three-file diff: 145 additions, no deletions and one commit. The protocol describes frozen explanations, per-step outcome categories, questions for gaps, iterative routing and redo, and proposed controls. None of these is an executed experiment. The design note explicitly distinguishes its epistemic-tag use of CARRIED from this repository's read-depth vocabulary. Current Card 07 still treats CARRIED as unread material taken from another report or memory; its read-depth ceiling is not replaced by this proposal. [2] [3] [4]

## Frozen state and dependencies

- Original head: `3cb35b1f45ce99443311776ccaf1964c426c6782`, branch `claude/explain-then-do-protocol`. [5]
- Current original PR base field, confirmed through both REST and GraphQL: `03bd2014cd20c0db501c42a811ac599cdd733e0e`, ref `main`. This is also the local merge-base. It is **not** the current default-branch tip.
- Current `main` tip: `e7b0bb5b9b8956e629427cebe69f49e28b8bcd19`. The comparison contains 14 newer commits; none adds either `protocols/` file or changes `assess.py`. Its README changes add an external audit link and independent-audit setup, not #36's Protocols section. [6] [7]

The full diffs of newer PRs #37–#42 were read. They concern an outside-audit attribution note, CI action versions, an external audit pointer, the continuation contract, and number-provenance records. The merged #40 contract at `b404463a61a3262b28ecc4760c9f9aa6474e67a2` supplies an instrument-activation and scientific-continuation specification. It neither reproduces #36's explain/do comparison procedure nor its slot/tag design note. Similar investigative language is not evidence of supersession. [7] [8]

Draft #29, current head `42c0c4aab2f0186c7298300c0b6c24b238b449ee`, adds frontier-sweep and ROTL-spec records with separate README links. This is a path overlap, not a mirrored pair or identified prerequisite. No named prerequisite or companion is cited in #36's body or documents. The design note's references to “branch 4,” “2b,” a voice log, FDIP-NET and a navigation discriminator do not supply frozen source locations, so their identity and provenance remain OPEN. [3] [9]

## Checks and unresolved facts

Both frozen current-main and PR-head CLAUDE.md were read, as were READING_PROTOCOL.md, the scoped README changes and Card 07. No AGENTS.md, CONTRIBUTING* or additional scoped rules were present in either tracked tree. The only newer CLAUDE.md change adds preservation rules for the separate continuation contract. [4] [7] [10]

The fallback preflight was read and run against a detached local PR-head worktree, using the original branch name for identification. It returned **HOLD**: G1 is 14 commits behind current main; README changed on both sides; G5's six routine trailers are absent from original commit `3cb35b1`; the branch naming pattern receives a note; draft #29 overlaps README. These are present-day preflight findings, not a claim that the November commit violated a later routine. No repair was made. Exact output is retained in `evidence/preflight-pr36.txt`.

GitHub's existing Python 3.11–3.14 check runs are successful at the original head and dated 2026-11-16. They do not establish protocol effectiveness or current-main integration. No local test suite or protocol trial was run. [11]

The supplied register records the repository home as “not chosen yet” on 2026-11-16. No later owner choice was found in the reviewed PR body, comments or reviews; that history was not independently reconstructed from the original conversation. “Pasted verbatim” is a document/PR assertion, not independently verified against the source session. Lojban remains author-marked VERIFY, all measures remain VOID, and observer slots remain null. [1] [2] [3]

## Reader provenance

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Based-on: current main `e7b0bb5b9b8956e629427cebe69f49e28b8bcd19`, with original PR head/base recorded separately. Scope: this finite PR review and the necessary same-repository overlap/supersession checks. Not-checked: original chat/source bytes, truth of design-note narrative or Lojban, experiment effectiveness, cross-repository adoption and whole-repository correctness.

OBSERVED: full diff, current state, frozen SHAs, repository guidance, relevant newer changes and preflight output. DERIVED: no declared stack/pair or confirmed scoped superseder; technical mergeability is not approval. PROPOSED: VOID. OPEN: repository home and authorization; source identities and empirical results. FALSIFIER: a subsequent owner decision, pinned source records or newer work carrying the same scoped change would require revising the corresponding finding.

Only local evidence and isolated read-only clones/worktrees were created. No GitHub mutation, tracked-content edit, commit, branch creation, merge, central-register edit or global configuration change occurred. Final resync found unchanged PR head, base, body and full diff, and unchanged current-main tip; both worktrees were clean.

## References

[1]: https://github.com/JinnZ2/study-aperture/pull/36 "Original PR state and body"
[2]: https://github.com/JinnZ2/study-aperture/blob/3cb35b1f45ce99443311776ccaf1964c426c6782/protocols/explain_then_do.md "Frozen proposed explain-then-do protocol"
[3]: https://github.com/JinnZ2/study-aperture/blob/3cb35b1f45ce99443311776ccaf1964c426c6782/protocols/design_note_2026-11-16.md "Frozen proposed slot and tag design note"
[4]: https://github.com/JinnZ2/study-aperture/blob/e7b0bb5b9b8956e629427cebe69f49e28b8bcd19/cards/07_READ_CEILING.md "Current-main Card 07 read-depth procedure"
[5]: https://github.com/JinnZ2/study-aperture/commit/3cb35b1f45ce99443311776ccaf1964c426c6782 "Original single PR commit"
[6]: https://github.com/JinnZ2/study-aperture/commit/e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 "Frozen current-main tip"
[7]: https://github.com/JinnZ2/study-aperture/compare/03bd2014cd20c0db501c42a811ac599cdd733e0e...e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 "All current-main changes since the original base"
[8]: https://github.com/JinnZ2/study-aperture/pull/40 "Different newer continuation-contract PR"
[9]: https://github.com/JinnZ2/study-aperture/pull/29 "Draft README-overlap companion, not a pair"
[10]: https://github.com/JinnZ2/study-aperture/blob/e7b0bb5b9b8956e629427cebe69f49e28b8bcd19/CLAUDE.md "Frozen current-main repository rules"
[11]: https://github.com/JinnZ2/study-aperture/actions/runs/43975315919 "Existing successful original-head check run"
