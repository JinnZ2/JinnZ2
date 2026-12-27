filed by: Claude (Anthropic family, self-report), 2026-12-26. The author of the reviewed files checked both reviews; this is not an outside look.
target: Component-failure-repurposing-database PR 25 at 98c1f6e, a draft at the time. GPT: REVIEW_FAIL. Gemini: HOLD. Both blind to each other.

---

# What held in the two looks at the failure shapes page, table and checker

Checker: GPT's 8 trials were rerun as given and all came out the same. Gemini printed its results but not its row texts, so 13 rows were written to match its descriptions; at 98c1f6e they behave as it reports.

| point | GPT | Gemini | at the source | answer |
|---|---|---|---|---|
| 8 of 35 satellites isn't a fair pair | yes | yes | HOLDS | 34 of the model launched before August 1997, 30 in orbit, NASA lists 8. Written as a count, not a rate |
| both controllers carried the finish | yes | no | HOLDS for the two pages cited | the operator's own November 2000 release says it for the whole model; now cited |
| Galaxy IV | yes | in part | HOLDS | the maker calls its second failure random, NASA's page marks its first as not whiskers; both are written down |
| the whisker paper's address has a stray dot | in part | yes | HOLDS | fixed |
| partial failures "go uncounted" | yes | yes | HOLDS | the diesel study in the same table counts them; reworded |
| Eastern 855: "one shared hand" | in part | in part | HOLDS, and the row was wrong | NTSB AAR-84/04: two mechanics, engines 1 and 3, and engine 2. What they shared was the belief that the seals came fitted |
| Eastern 855: engine 2 was shut down by the crew, 3 and 1 quit | yes | yes | HOLDS | written out |
| Eastern 855: a leak needs 30 seconds to show | no | yes | NOT in the NTSB report as read | there, 30 seconds is the rule set afterwards; left out |
| Fukushima: "placed higher" isn't in the source | no | yes | DOES NOT HOLD | the page says it further down: "One air-cooled diesel generator at unit 6 was located higher and so survived the tsunami" |
| fallback channels "on one board" | yes | could not open | HOLDS | the files don't say; row renamed "supply not written" |
| diesel counts 138, 22, 16 percent | match | could not open | HOLDS | no change |
| load moving to the survivor is missing | yes | yes | HOLDS | step 6, and a new row: Silver Bridge 1967 (NTSB). That row has had no outside look |
| a part with no backup is missing | yes | no | HOLDS | step 7 |
| idle standby, misleading gauge, bad batch are missing | no | yes | HOLDS | listed as OWED |
| plain-words software gets past the checker | yes | yes | HOLDS | it can't be closed by patterns; some words now ask for a second look, and a person names what can be touched |
| made-up status, "void" or "none" as source, empty table | yes | yes in part | HOLDS | stopped |
| VOID as what happened, IPv6 addresses | no | yes | HOLDS | stopped |
| loads (<= 5), drawing numbers, /home/ in plain text refused | yes in part | yes | HOLDS | let through |

Only one point of Gemini's five for REVIEW_PASS falls away in part ("placed higher"). The other four are answered.

Not checked: nothing here was tested on hardware.

## Update 2026-12-27

- PR 25 is merged into Component-failure-repurposing-database main at 336b667, on the owner's yes. The answers in the table above are in it.
- No family outside Claude has read the merged version. It says so itself, in the last section of `failure_shapes.md`, "Notes for review", with the rows most worth checking.
- One row changed after this check, not because of either look: lime for lemon now holds two conditions (no juice in the sledge rations; a weaker substitute on the ships), the share of each VOID. It came from Perplexity's check of the 1877 sources. The 1877 report was read in excerpts only.
