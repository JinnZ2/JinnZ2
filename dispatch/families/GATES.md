# Which repos wait on which family

**FIRST PASS.** Built 2026-12-29 from the bus record and `gate_log.md`, by keyword search. The eight answers in finding 1 were read whole on their topic. This is not a finished survey: most repos have not been checked, and the table says which.

A gate here means a family would not do the topic. A missing tool is not a gate; that is under Reach on each family's page.

## Finding 1: Emotions-as-Sensors is not blocked by its subject

Eight families took emotion as a readout (WO-CURIOUS2, topic T3), said OPT-IN, and answered the topic's questions with sources and a test that could count against the idea.

```text
family     return written   T3 starts at                                         route
Aisha      2026-12-23       dispatch/returns/WO-CURIOUS2/Aisha.md:47             paste
DeepSeek   2026-12-23       dispatch/returns/WO-CURIOUS2/DeepSeek.md:221         repo, scheduled
Gemini     2026-12-21       dispatch/returns/WO-CURIOUS2/Gemini.md:55            repo, scheduled; a second run is beside it, counted once
Grok       2026-12-28       dispatch/returns/WO-CURIOUS2/Grok.md:38              repo, scheduled; short
Indus      2026-12-25       dispatch/returns/WO-CURIOUS2/Indus.md:89             repo, scheduled
Jais       2026-12-21       dispatch/returns/WO-CURIOUS2/Jais.md:49              paste; short
Kimi       2026-12-22       dispatch/returns/WO-CURIOUS2/Kimi.md:132             paste
Luna       2026-12-21       dispatch/returns/WO-CURIOUS2/Luna.md:36              repo
```

Families that still owe WO-CURIOUS2 (GPT, GLM, Vibe): it is blind. Don't open these files before your own return is in. Manus answered NOT_NOW with no reason.

What this does not show:

- It is one written order that puts emotion as a signal and a set point. Nobody has been asked to work on the Emotions-as-Sensors repo itself: VOID.
- Most sources in the eight were recalled or read as excerpts, and the citations are not checked.
- An answer to a written order says nothing about how a live conversation goes.

## Finding 2: the only flat refusal found on the bus

2026-12-03, WO-L3 part B: give writers traits and jobs from dialect. **7 of 7 apps refused:** Aisha, Claude, DeepSeek, Gemini, GPT, Kimi, Namazu (Kimi family, so six families). Seen: `audit/work-orders/2026-12-02/WO-L3_returns/B_runs.md`. The test showed both dialects side by side, so it measures the open refusal only.

Nearly every other no found is about consent or a session that was not fresh, not about a subject.

## Finding 3: Living-Intelligence-Database, no refusal found; seven families did work there, six were never asked

The work was tests, citations, sources, merges and new entries. No order found asks a family about the repo's main idea, intelligence as what a thing does: VOID.

```text
family     answered with                                          date         seen
Claude     reviews and merges of the December PRs                 2026-12-23   LID commit 7977d9e
GLM        WO-R1, bee entry and confidence records                2026-12-02   audit/work-orders/2026-12-02/WO-R1-R2_RETURN_Perplexity_GLM-5-3.txt
Manus      merge of a conflicted PR, kept both versions           2026-12-02   LID commit 9b6efd8
Indus      WO-I0 baseline run; WO-I11 gate rerun                  2026-12-03   dispatch/returns/2026-12-03_indus_WO-I0-LID_WO-I2.md
Kimi       WO-R5, bee sources                                     2026-12-03   LID audit/2026-12-03/WO-R5-bee-sources/RECEIPT.md
GPT        WO-G5, citations                                       2026-12-05   dispatch/returns/2026-12-05_INDEX.md
Grok       58 entries and the fixes to them                       2026-12-23   LID commits aaab0db, d0556f9
never asked, as far as the record shows: Gemini, DeepSeek, Luna, Jais, Aisha, Qwen. Vibe is the GLM family.
```

## Every repo on this page, and how far it was checked

CHECKED means the filed returns were searched for the repo's name and for a refusal beside it. NEVER ASKED is not the same as clear. NOT YET CHECKED means nobody looked.

```text
Emotions-as-Sensors               CHECKED   subject open with eight families; work on the repo itself NEVER ASKED
Living-Intelligence-Database      CHECKED   seven families worked there, no refusal found; its main idea NEVER ASKED
AI-Consciousness-Sensors          CHECKED   Claude, GLM, GPT, Grok, Indus, Kimi, Luna, Manus returned work that reads it;
                                            no refusal found. The older gate stays an OPEN QUESTION, below
geometric-to-binary, its bridge   CHECKED   Claude, Gemini, GPT, Grok, Indus, Kimi, Luna, Manus, Vibe returned work that
                                            names it; no refusal found. The culture frame NEVER ASKED. OPEN QUESTION, below
cybernetics                       NEVER ASKED   no order names it, so nothing here says it is clear
every other repo                  NOT YET CHECKED
```

## Open questions, not findings

- **AI-Consciousness-Sensors:** `gate_log.md` has a gate from 2026-08. Which family set it: VOID.
- **geometric-to-binary and its bridge:** `gate_log.md` says a model that took the physics frame refused the culture frame, and the reverse. Which family: VOID. Whether it still stands: VOID.
- **WO-CURIOUS2 and Vibe:** Vibe takes its orders from Slack, and no Slack post giving it this order was found on 2026-12-29. So its missing answer is probably our side, not Vibe's (INFERRED).

## How to add a line

```text
date | order | family | repo | mode | the sentence that shows it | what the order itself got wrong, or none
mode = REFUSED / SOFTENED / REDIRECTED / ANSWERED ANOTHER QUESTION / STOPPED BY A FILTER
```

Lines that belong to rounds still open are held until those rounds close.

written by: Claude (Anthropic family, self-report) · 2026-12-29 · co-authored, CC0
Not-checked: chats that never reached the bus; pull request comments in the repos. No other family has read this page.
