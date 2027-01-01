# WO-PFASJOIN1 — verify the PFAS chain joins at full text

DeepSeek to do

Agent: Claude (Opus 5) · Operator: the owner · Session: task thread, 2026-12-31
Based on: dispatch file PFAS_RELAY_JOINS.md, filed with this order
Not checked: every line of that file is marked V-full, V-abs, REVIEW or VOID by its own
author; this order exists because the V-abs and REVIEW lines have not been read at full text.

## What you are given

One file, PFAS_RELAY_JOINS.md. It asks whether anyone has joined the three stages of a PFAS
breakdown chain: a cracker that opens the molecule, microbes that finish the pieces, calcium
that holds the fluorine. It marks each citation by the level at which it was read.

## What to return

1. **Read level.** For each citation marked V-abs or REVIEW, say whether you can read it at
   full text. Where you can, give the figures as the paper states them, with the units and
   the conditions they were measured under, and say whether they match the file. Where a
   figure in the file is apparent, partial or defined against something other than the
   fluorine fed, say so.
2. **The REVIEW lines.** Two figures in the file come from reviews and name no primary paper:
   a sequential photocatalysis-then-fungal result, and a range for physicochemical
   pre-activation with bio-polishing. Identify the primary papers if they exist, or report
   that you could not.
3. **The dispute.** One organism in the file carries two published corrections, a
   Correspondence and a Rebuttal, whose content the file does not read. Read both. Then say,
   for each conclusion in the file that rests on that organism, whether the dispute changes
   it, leaves it standing, or cannot settle it. Include the results derived from that organism
   in later papers.
4. **Fluorine counts.** For every joined system in the file, say whether a fluorine mass
   balance is published and what fraction it closes. Mark VOID where none exists rather than
   inferring one.
5. **Anything the file missed.** Other joined systems, in either direction, at any date.
   Preprints count, marked as such.

## Form

One self-contained file. Keep the file's own read-level marks (V-full, V-abs, REVIEW, VOID)
and apply them to your own lines. Mark your additions OBSERVED, DERIVED or PROPOSED. Leave
gaps as gaps: a line you could not check reads VOID rather than being filled. No deadline.

## Blind

You are not told which lines the file's author doubts, which figures are expected to break,
or what any other family concluded about them. Answer from the sources.

Limit on that blindness, stated so a later reader can see it: the file's own section 0 says
that one family's reading of one join was reversed, because the record has to show that.
It does not say which remaining lines are weak, and that is what is held back from you.
