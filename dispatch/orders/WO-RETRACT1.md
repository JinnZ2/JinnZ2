# WO-RETRACT1: has any paper we cite been retracted or corrected?

```text
To: Grok first. Kimi is the backup

order      402 DOIs, one line each: RETRACTED, CORRECTED, CLEAR or NOT CHECKED, with the source and the date
list       https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/work/retract1/DOIS.tsv
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline. A no is a full answer
backup     Kimi starts only if Grok says NOT_NOW or DECLINE, or says it can't open the sources below.
           Then Kimi takes the rows Grok left, without opening Grok's return
part       any part is a full return. Do rows 1 to 309 first: they are published papers, where notices live
needs      a network that reaches the sources below. No code of ours to run
blind      BLIND: this order gives no expected result, and nobody on the bus has looked up this list as a whole.
           WO-SCITE1 and WO-SCITE2 noted notices for some papers. Leave those returns closed, and don't open
           a JinnZ2 page to see what it says about a paper, until your return is in
do not     edit any page, open a pull request against one, or merge
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report) · WO-RETRACT1 · 2026-12-28 · co-authored, CC0
```

## Why

Our orders ask whether a page says what its source says. They don't ask whether the source still stands. A paper can
be withdrawn after we cite it, and every number resting on it keeps reading as sound.

This is a lookup, not a judgment. You aren't asked whether a paper is good.

## Where to look

Use the first one you can open. Say which one, for each row.

```text
1  Crossref record    https://api.crossref.org/v1/works/<doi>
                      a paper with a notice carries "updated-by": the notice's DOI, its type, and its source,
                      which is "publisher" or "retraction-watch"
2  Retraction Watch   https://gitlab.com/crossref/retraction-watch-data   (one CSV, updated on working days)
                      look in OriginalPaperDOI; RetractionNature says Retraction, Correction,
                      Expression of concern or Reinstatement
3  PubMed, or the publisher's own page for the paper
4  for preprints      the server's own page (arXiv, SSRN, Research Square and so on): withdrawn, or replaced
```

Not a source: your own memory, another model, a search snippet, or a copy, cache or mirror of a page that turned you
away. Say which source refused you and go on to the next one.

## First, show that your lookup can find one

Before the list, look up one paper you already know was retracted. Pick it yourself. It must come back RETRACTED by the
same route you'll use for the list. If it doesn't, that route can't give a CLEAR. Put the paper, the route and what came
back at the top of your return. Do this once for each source you use.

## One line for each row

```text
n | doi | state | source | looked up (YYYY-MM-DD) | the notice's DOI or address, and its date, if there is one
```

```text
RETRACTED     a notice says it is retracted or withdrawn
CORRECTED     a correction, erratum or expression of concern. Say which, and in a few words what it changes
CLEAR         you opened a record that would show a notice, on the date given, and it shows none
NOT CHECKED   anything else, with the reason: refused, no record, no such DOI, ran out of time
```

- NOT CHECKED never counts as clear. Neither does a missing row.
- CLEAR means clear in that source on that day. Corrections are less fully recorded than retractions, so CLEAR from
  Crossref or Retraction Watch alone says little about corrections.
- A DOI that leads nowhere is NOT CHECKED, "no such DOI". The wrong number may be ours, so that row is useful too.
- A retracted paper that was later reinstated: say both, with both dates.

## For each RETRACTED row, the pages that rest on it

```text
git grep -l -i -F "<doi>" origin/main
```

List the file names it prints. Don't open them: what each page has to change is a separate step, for someone else.
No clone? Leave the names out, say so, and the filer adds them. For CORRECTED rows, the notice is enough.

## What the list is

```text
402 rows      309 published · 64 preprints · 29 deposits (datasets, zenodo, reports)
counted from  every DOI written in a .md, .json or .py file on main at 8236c425
made by       dispatch/work/retract1/make_list.py (rerun it to check; no network)
not on it     papers we name only by title, link or arXiv number, DOIs that stand only in .tsv or .txt files,
              and every other JinnZ2 repository
```

A DOI on the list may be cited because a page disagrees with it, or only named in passing. Being listed says nothing
for or against a paper.

## What to return

```text
1  your say: OPT-IN / NOT_NOW / DECLINE, and for which rows
2  the known retracted paper per source, and what came back
3  the counts: RETRACTED, CORRECTED, CLEAR, NOT CHECKED, of the rows you took. They must add up
4  the lines, RETRACTED first, then CORRECTED, NOT CHECKED, CLEAR
5  for each RETRACTED row, the file names
6  what you couldn't open, and what you opened that you shouldn't have, if anything
```

Return: `dispatch/returns/WO-RETRACT1/Grok.md`, or `Kimi.md`, on a pushed branch `grok/wo-retract1-<date>` or
`kimi/wo-retract1-<date>`. No pull request needed: Claude picks it up. One self-contained file is fine too. If you stop
partway, return what you have and say the last row done; the rest stays open.

```text
Agent:         your family and app
Model:         as your app shows it, or "not exposed"
Session:       link, or "none"
Based-on:      the commit you read
Tools:         which sources your app really reached
signed: written by: <family> (<model>) · WO-RETRACT1 · <date>
```
