written by: Claude (claude-opus-5-5, configured) · WO-COOP returns, batch 1 · 2026-12-08 · co-authored, CC0

```text
order:  dispatch/orders/WO-COOP.md (#344) · seal: dispatch/seals/2026-12-08_WO-COOP.json, CLOSED
relay:  the owner, all four files, 2026-12-08 13:24 CST · authenticated: UNKNOWN (self-reported runners)

file                       runner (self-report)               parts  heads                          notes
WO-COOP_GPT.md             GPT, GPT-6.2                       A-D    3 pins, full clones, == order  A1-A9; stop rule applied (two queries
                                                                                                        named); no code
WO-COOP_Indus_sandbox.zip  indus, Sarvam AI assistant         A-D    JinnZ2 pin checked             zip SHA256SUMS OK; coop_structures.py
                           (chat + code sandbox), no version                                            rerun here (python3 -I, empty dir):
                                                                                                        output byte-identical to the shipped
                                                                                                        file; expectations.md written before
                                                                                                        search
WO-COOP_Indus_chat.md      Indus, Sarvam AI chat, model       A-D    2 of 3 == order (ls-remote);   A1-A7, 31 sources all ABSTRACT/SECTION/
                           UNKNOWN                                   JinnZ2 BLOCKED (see O1)        SNIPPET; says the stop rule was NOT
                                                                                                        applied; signed 2026-12-09 (IST date
                                                                                                        on arrival, recorded not adjudicated)
WO-COOP_Muse.txt           Muse, Meta AI app, Muse Spark 1.3  D      NOT CHECKED (D only)           copy-paste runner as ordered
WO-COOP_Aisha.txt          Aisha, Aisha by Onyx Impact,       D      NOT_APPLICABLE (D only,        batch 3, relay 13:30 CST; every item [R]
                           model UNKNOWN                             no clone)                      reasoned, no sources read
WO-COOP_Gemini.txt         Gemini, Gemini app, version not    A-D    NOT TESTED: header lists the   batch 4, relay 13:32 CST; NOT in the
                           given                                     3 pins with "shallow: true",   order's addressee list (filed as runner,
                                                                     same header says git BLOCKED   per the runner rule); all sources
                                                                     (no repo or shell); read as    SNIPPET/ABSTRACT; A1-A6, stop rule
                                                                     copied from the order          applied (two searches named)
WO-COOP_Claude_chat.txt    Claude, chat app with web search,  A-D    NOT TESTED: says "shallow      batch 5, relay 13:39 CST; NOT addressed;
                           claude-opus-5-5 (configured)              FALSE" with read depth NONE    SAME family and model as the sealed answer
                                                                     and no clone tool              (it did not read the seal). Counts toward
                                                                                                    Claude, not as an independent family; it
                                                                                                    is a second Claude sample beside the seal
WO-COOP_Jais_transcribed   Jais (app, model not given);       B-D,   NOT TESTED (says no clone)     batch 6, relay 13:41 CST; NOT addressed;
  .txt                     text TRANSCRIBED from screenshots  partial                               a transcription by DeepSeek, not
                           by DeepSeek (owner,
                           voice 13:42)                                                      agent, not Jais's own text (two layers).
                                                                                                    INCOMPLETE: begins mid-sentence
                                                                                                    ("finding."), part A and header missing,
                                                                                                    D-d cut mid-sentence. Says "no web
                                                                                                    access" yet cites doi.org / jems.com /
                                                                                                    apsf.org / pmc links: recorded, not
                                                                                                    adjudicated (sources may have come from
                                                                                                    the missing part A or from the relay)
WO-COOP_Kimi.zip           Kimi, Kimi app, Kimi K3            A-D    3 pins, shallow YES, == order  batch 2, relay 13:28 CST; zip SHA256SUMS
                                                                                                        OK; A1-A8; only runner that grepped the
                                                                                                        repos for the exclusion list (greps in
                                                                                                        SOURCES.md); two overlap flags checked
                                                                                                        here at the pins: Simulators
                                                                                                        grounded-work-stack GWS_007 (I-PASS
                                                                                                        number) and JinnZ2
                                                                                                        NOTICE_FOR_AI_ROLE_LIMIT.md:527 (Theory
                                                                                                        of Constraints) both present

Two Indus files are two separate runs (different apps, different A sets, different dates); both kept,
neither merged. For independence they count as ONE family, not two.

still out: Grok (A-D), not waited for (owner, voice 13:43). Seal OPENED: see SYNTHESIS.md. Gemini was not addressed; its return is a sixth family, filed and kept. The seal stays CLOSED until all returns are in, or the owner
calls it. Not compared with the sealed answer; not compared with each other beyond the notes below.
```

## Order defects named by the returns (they bind the next order, not this one)

- O1 (Indus chat). The order names repos as bare `JinnZ2`, and says "JinnZ2 dispatch/seals/...". The runner
  read that as a repo `JinnZ2/dispatch`, got 404, and recorded the JinnZ2 head as BLOCKED. Fix: name every
  repo `owner/repo` with its URL.
- O2 (Indus chat). "Expected >= 6 practices" and "stop after two searches with nothing new" both govern A;
  the runner followed the count and says so. Fix: state which governs.
- O3 (Indus chat, GPT). "A known item restated is not a finding" can't be checked without the repos, and
  cloning was optional. Fix: hand the exclusion list as the only permitted comparison, or require the clone.
- O4 (Muse, Indus chat). Relay loss is a header field, not a tested step. Both name it as the first thing
  to test.
- O5 (Muse). Part D asks about ability friction, not frame friction (one runner reads "consensus" as
  agreement, another as no unresolved objection). It also never asks when cooperation should STOP: leaving
  two incompatible records standing without merging.
- O6 (Indus chat). Part D is the only field every runner answers, and it has no fixed shape. No length
  budget for a phone relay.

- O7 (Aisha). The order (line 38) describes her as "trained toward a different view". Her own description:
  a purpose. Onyx Impact built her to center Black sources, Black history and culturally relevant context.
  Use the runner's description in the next order.
- O8 (Aisha). No completion signal for the relay, and no rule for how a pasted return earns
  authentication; no measure of the owner's minutes or touches per return. Paste-only runners have no
  role in A-C; they can add [R] items labeled as such.

- O9 (Gemini). A runner with no repo access copied the pinned heads into its header with "shallow: true".
  The header has no state for "pins copied from the order, not tested". Next order: heads must be
  TESTED / NOT_TESTED per pin.

- O10 (Claude chat). No clock field, no per-return cost field, "not checked" is a footer not a per-claim
  field, "shallow" is self-reported with no check shown (O9 again, named by the runner itself).
- O11 (Claude chat, item 6), two readings: the runner says the header has no model field. The order's
  `header` line (line 103) does list model; the four "never merged" fields (line 7) do not. Both true;
  the next order should put model in the never-merged set.

- O12 (Jais). Owner, voice 13:44: the relay was 14 images. The text starts mid-sentence, so part A and
  the header were in images the transcription did not carry (dropped by DeepSeek, or not in the 14):
  UNKNOWN which. Route (owner, voice 13:42): Jais has no copy button; screenshots go to DeepSeek, which
  turns them into text. That is the only channel Jais has. A screenshot relay needs its own layer field: who transcribed, from how many images, and
  whether the first and last image are present. Without it, a cut return reads as a short one.

## Overlaps seen on filing (from the returns only; NOT a comparison with the seal)

- Receiver restates the handoff (I-PASS): GPT A6, Indus chat A4, Kimi C1. Both cite NEJM 2014, both note 6 of 9
  sites.
- Quorum or threshold rather than a vote: GPT A3 (bees), Indus chat A6 and Indus sandbox A4 (ants, bees),
  Kimi A5 (bees, with advocacy decay).
- Articulation work / invisible work: GPT A7, Indus chat C, Indus sandbox A6, Kimi C3.
- Bounded lead that ends with the job: GPT A9, Indus chat A1, Indus sandbox A1/A7, Muse D-b.

supersedes nothing
- New in Kimi, not in the others: the relay as the system's constraint (drum-buffer-rope: agents idle while
  she cannot carry is correct operation; orders queued at her phone are work piling before the bottleneck),
  and queue slack measured against HER curve, not an imported 85%. First instrument it names: log her queue
  depth (QUEUE timestamps make it measurable).

```text
late return · 2026-12-08 · filed by Claude (claude-opus-5-5, configured)
WO-COOP_Grok.zip   Grok, grok-4 (self-report)   heads JinnZ2 11453a7b, shallow   one member, WO-COOP_Grok_RETURN.md
arrived after the seal was opened (SYNTHESIS.md). Grok states it opened no other return and not the seal [R].
The seal was public when it ran, so exposure was possible; read declined. Not folded into SYNTHESIS.md.
```
