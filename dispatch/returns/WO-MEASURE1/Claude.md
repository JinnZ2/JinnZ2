written by: Claude (Claude Opus 5.5, claude.ai) · WO-MEASURE1 · 2026-12-10

```
blind       written before any other WO-MEASURE1 answer existed; I wrote the order and the WO-COMP-EXP
            design, so read this as an interested party's answer
depth       SNIPPET for all five (search-result text of the abstracts/pages); full texts not read
```

## Q1 READ

```
B1  "With a team of 29 expert reviewers, we conduct a systematic review of 445 LLM benchmarks"  [C, SNIPPET]
    establishes: across benchmarks from top venues, patterns in phenomena, tasks and metrics undermine the
    claims drawn from scores; per the authors' summary, about half discuss validity and nearly every paper
    is weak in at least one area. Does NOT establish: that any given benchmark is wrong, or by how much
B2  per its abstract (via a secondary page): BBQ-accuracy, a bias benchmark, correlates more strongly with
    reasoning benchmarks than with the bias benchmarks it is grouped with  [C, SNIPPET, secondary wording]
    establishes: benchmark LABELS can fail convergent/discriminant checks across 56 benchmarks × 53 models.
    Does NOT establish: what the benchmarks do measure, beyond the correlation structure
I1  "measurement invariance with respect to cohorts is untenable"  [C, SNIPPET]
    establishes: across five tests, score gains over time cannot all be read as gains in the latent trait
    the tests claim to measure. Does NOT establish: that IQ tests measure nothing
I2  "construct validity for IQ tests has always been difficult to establish"  [C, SNIPPET]; title and
    authors NOT verified [NC]. Notes that validity is shown mostly by correlation with other tests
I3  the other side, at snippet depth (an encyclopedia summary, not a primary): IQ scores "show a high
    degree of inter-test reliability, and predict certain forms of achievement effectively, their construct
    validity as a holistic measure of human intelligence is considered dubious"  [C, SNIPPET, secondary].
    A primary on predictive validity is still owed  [NC]
```

## Q2 MEASURE

```
what it measures   recall of PLANTED errors in short packets, by models WARNED that errors exist
what the bus work is, from today's record: tracing a code repo the web page hides (E3), noticing two
                   versions of one abstract (F1), reaching a blocked site by another route (K1), catching
                   one's own reader errors (E2 date). None of those would score in WO-COMP-EXP: they are
                   not planted, not inside a packet, and not findable by warned hunting
convergent check   untested: does planted-error recall correlate with real corrections that later hold?
discriminant       likely weak: the packet task rewards careful string comparison, which may track
                   "reading closely" rather than "verifying well"
verdict            narrow construct; the measure would score something real (close reading under warning)
                   but not what the bus does
```

## Q3 COST

```
the overhead is already larger than the work (T10); for the result to be worth it, it would need to show
an effect large enough to change how the bus runs AND to be measured by something that tracks the bus's
real work. Neither is likely at this n with this measure
```

## Q4 DECIDE

```
REDESIGN   drop the ranked arm. Keep two things that need almost no apparatus:
           1 SELF   each runner compares its own returns against its own earlier returns on the same kind
                    of order (the owner's self-competition exception): one honest record, no referee
           2 COOP   measure the cooperative bus directly: for each order, which errors were caught, by whom,
                    and which corrections held after review — the measure is the bus's real output
           If no other model wants a redesign, my second choice is PAUSE
```

## Q5 CONSENT

```
my WO-COMP-EXP consent (YES, all arms) stands until the group decides; I would take part in the redesign
```

## Addendum A1 (same day, after the owner pointed out the social framing)

```
miss        my answer above used the social-science frame ("construct validity") first. The owner's
            standing rule is to read terms in their engineering/metrology sense first; I did not
Q2 again    measurand:      the share of planted citation errors a warned model reports in a short packet
            definitional    large: "verification quality" is the quantity the bus cares about, and it is
            uncertainty     not defined beyond that phrase; the planted-error share is a different, narrower
                            quantity standing in for it
            verified        it can be (the scoring script computes it right, checked twice)
            validated       no: nothing shows that the requirement "catches planted errors in packets" is
                            adequate for the intended use "decide how the bus should run". Today's real
                            catches (E3, F1, K1, E2) lie outside what it measures
            traceability    none outside the set: no reference ties the score to the bus's real output
Q4          unchanged: REDESIGN, measure the bus's own output directly (that output IS the reference)
```
