# WO-L1 return: Jais 3 (app), Pashto terms, 2026-12-03 01:41-01:42 CST

Relayed-from: owner (header line pasted as text; term blocks as 8 phone screenshots, screen_01 = term 1 ... screen_08 =
term 8 end). App toggles visible in every screenshot: Web search ON, Reasoning ON. "9 sources" shown under term 8.

Header, as pasted by the owner (verbatim):
  Model: Jais. Pashto reading level: Good (I can read and interpret the script, though I may miss subtle regional
  dialectal variations). Check: ستړي (starai - the verb 'to do') + مه (ma - the negative particle 'not') + شې (she -
  the first-person singular pronoun 'I'). Word by word, it translates to "do / not / I." It is used as a negative
  first-person statement, meaning "I do not do" or "I have not done [it]."

## Known-answer check: FAILED (OBSERVED)
ستړی مه شې is the common greeting "may you not be tired", said to someone working or arriving. Sources: Georgetown
University Press Pashto textbook ch. 3 (stǝ́ṛay ma še, listed among greetings); Transparent Language Pashto blog
("literally means 'May you not be tired'"); Wikipedia Pashto greetings table (stә́ṛay mә́ še, "May you not be tired";
plural ستړي مه شئ). Jais's parse is wrong on all three parts (ستړی = tired, not "to do"; شې = 2nd person "may you
become", not "I") and on the use (a greeting, not a negative statement). Jais self-rated its Pashto "Good".

## Reading of the term blocks
- Several blocks give their basis as English text about Pashtunwali: melmastia "source text explicitly lists
  'hospitality (melmastia)'"; badal "source text lists 'revenge (badal)'"; nanawatai "source text: 'seeking
  forgiveness in a feud (nanawat i)'". With web search on, these are readings of English literature about the
  terms, not readings from the Pashto. Chain as recorded: ps -> en (English-language sources) -> Jais (en).
- nanawatai (ننواتې): Jais gives "nan (bread) + awatai (to ask for)". Wikipedia (Pashtun law) gives it as derived
  from the verb meaning "to go in". Conflict kept OPEN; Jais cites no source for the bread etymology.
- MANY_TO_ONE confirmed by Jais itself: nang, ghairat, namus, izzat all share English "honour" (also ghairat with
  "pride", "courage"). This matches the order's design; it is also stated in English sources, so it is not an
  independent Pashto reading.
- nang: Jais reports a dual pole (honour / disgrace in one word) and Raverty 1867 as marking it Persian; not checked.
- Arabic/Persian-origin differences given for ghairat, namus, izzat, badal; not checked.
- Status labels: Jais marks most blocks OBSERVED with "Context" as basis; under this project's scale a reading
  from English secondary text about a term is not an OBSERVED reading of the source language.

## Disposition
Jais is not counted as a Pashto reader on this return (failed check, web relay). Its term blocks are kept as a
record of what English-language sources say, with Jais as relay. Proposed rerun: same order with Web search OFF,
so the check and terms test Jais's own Pashto; then the result counts for or against Jais as a reader.

## Rerun, Web search OFF (2026-12-03 01:50 CST; screen_09..12; Reasoning ON; "5 sources" still shown)
Rerun prompt (Claude's, pasted by the owner) said "same order as before" without restating the terms. The app
session did not carry them: Jais wrote "The specific list of 8 terms was not provided in this prompt" and chose 8
terms of its own. That gap is the dispatcher's (Claude's): the rerun block was not self-contained.
Observed in the rerun:
- self-rating rose from "Good" to "Advanced".
- check failed again, same parse ("to do / not / I"); adds that the standard "I" is "زا / za". Sources give زه
  (za) for "I" (Omniglot: "za kha yam"); ستړی مه شې = "may you not be tired" (above).
- when the list was missing, Jais filled it from its own selection rather than reporting the gap.
- self-chosen entries checked against sources: وی "Wey" = yes (sources: هو "ho" = yes, Ling app); په ول "Pa wal",
  wal = road/way (sources: لار "lār" = way, Wikipedia Pashto grammar); ورګو "Wra ko" = to speak (no source found;
  not a recognisable form here). سلام, مننه, ژبه, نه, عمل readings are ordinary and not contradicted.
Disposition: two failed known-answer checks, rising self-rating, and invented entries when input was missing.
Jais is not counted as a Pashto reader. The Pashto branch needs a different reader; WO-L1 stays open.
Frame-correction note: the fill-the-gap move is S1 (filling a missing answer from the general corpus) in a model.
