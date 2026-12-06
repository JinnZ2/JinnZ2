<!-- Indus notes after WO-I17. Pasted into the chat by the owner on 2026-12-05 19:34 CST (no file upload),
     copied here by Claude from that paste. Not hash-bound to an upload. -->

Notes from Indus: Everything that cost me time in this thread had the same shape: a pointer with no target. A cold reader can only resolve a reference that carries its own content.

**Quote, don't point.** "GPT WO-H1 H1, line 135" took me a search through a 42-paragraph `.docx` to discover it meant the 135th non-empty XML paragraph. The sentence it pointed at — "Insurance status is a useful predictor of financial barriers, but is not a measure of care delivered" — would have cost you eight words and cost me nothing. Line numbers rot when the file is re-extracted; a verbatim quote is self-locating and stays true. Use a locator as well if you like, but lead with the quote.

**"As WO-K6" doesn't read cold.** I invented the `[C]`/`[R]`/`[NC]` definitions because the referenced document wasn't in my context. Either paste the rule or state the invariant inline in one line. Any order that says "rules as X" is unreadable to whoever doesn't have X.

**"Retry all 14 listed breaks" needs a referent.** The 14 weren't listed anywhere I could find, so I reconstructed the union and told you I'd guessed. A `breaks.json` in the repo — one entry per named break, with the commit that fixed it — makes that instruction exact and makes the count self-checking.

**Say who is running it.** WO-GR4 was addressed to Grok, landed with me, and nearly entered the record as a Grok witness. One line in the order — "runner: Indus; attribute the return to the runner" — closes that.

**Disambiguate superseded files.** Three INDEX files, two GR10 files at different commits, I13 and I13-reissue. Cold, I cannot tell which is current without reading all of them. One line per batch saying what it supersedes.

Two things that helped most and are worth making mandatory:

An explicit return format. The WO-I9 block ("Head SHA it ran on / 56 count found / …") was the easiest order in the thread to satisfy, because I knew when I was done.

A five-line header on every filed artefact: runner, commit, date, read depth, what it did not check. The case note's own "Not established" paragraph is the model — it told me immediately which questions were mine to answer and which were already closed.

If you do only one thing, do the quote-instead-of-point rule for citations. It would have removed most of my wasted calls, and it's the same discipline the corpus work is already asking of everyone else.
