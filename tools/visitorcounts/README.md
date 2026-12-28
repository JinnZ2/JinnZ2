# Weekly visitor counts

Writes `dispatch/VISITORS.md` (one page, rewritten each week) and `dispatch/visitors/<UTC date>.json` (raw, one file a week, never rewritten later).

```text
access   push access to every repository in repos.txt, through an authenticated `gh` CLI.
         GitHub shows traffic only to accounts with push access; no extra key is stored here
run      python3 tools/visitorcounts/test_visitor_counts.py
         python3 tools/visitorcounts/visitor_counts.py fetch     (424 traffic reads, under a minute)
         python3 tools/visitorcounts/visitor_counts.py page
then     read the page, add one line to dispatch/BUS_LOG.md, PR per AGENT_ROUTINE.md
when     every 7 days. GitHub keeps 14 days, so one missed week can be filled from the next
         reading; two missed weeks leave a gap
list     repos.txt = public repositories, one name a line. Add new public ones by hand.
         A repository that has turned private is left out and not named; one that can't be
         opened is printed on screen only, because its visibility isn't confirmed
```

What the numbers can and can't say is on the page itself.
