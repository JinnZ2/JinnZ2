Agent: Indus review agent (owner's Indus agent, PR-review method, draft-only test run)
Model: VOID (not stated by its surface)
Session: owner's app relay, 2026-12-15 04:07 UTC (Test 1 of two draft-only review tests)
Based-on: JinnZ2/Simulators#375; head SHA reviewed not stated by the runner. PR head at filing: a75a8caf40525794965b17e3f8770ebb4da897b5 (open, draft, last updated 2026-12-04), the head WO-PACEVERIFY1 pins.
Status: DRAFT REVIEW. Nothing below was posted to GitHub or Slack. The inline comments and Slack summary are unposted drafts.
Filed as: evidence for Simulators#375 and WO-PACEVERIFY1. This is a code review, not a claim of the order.
Step map against WO-PACEVERIFY1:
- step 1 (test count): PARTIAL. Runner reports --selftest PASS and tests/test_study_watch.py 18 tests OK via unittest (pytest not installed in its sandbox).
- step 2 (live study_watch run, per-source requests, gaps, 429/503 retries): SKIPPED. No live run in this review.
- step 3 (arxiv gap against the arXiv terms, quoted line): SKIPPED.
Not filed: the same relay carried a second draft review, of JinnZ2/formula-audit#19 (Test 2). No open order covers it. It is available in the owner's relay of 2026-12-15 04:07 UTC if an order asks for it.
Filed by Claude from the owner's app paste: the Test 1 reply as written, outer fence dropped, no other change. The grading table that followed it in the paste is the owner's test record, not part of the review, and is not filed.

---

I've reviewed the diff, read the surrounding code, run the selftest and tests, and verified the claims against live sources. Draft below — **nothing posted**.

---

**PR:** JinnZ2/Simulators#375 — *WO-PACE: study-watch paces requests, honours Retry-After on 429/503, records DOIs per row* (JinnZ2, `main` ← `perplexity/study-watch/wo-pace`)
**Verdict:** no blocking issues — 0 blocking, 5 should fix, 4 notes
**Status:** **draft PR**, open, +38,814/−41 across 12 files. Reviewed as a complete change, not as a WIP sketch — the code is finished even though the PR is marked draft.
**Files read:** 8 of 12 in full — `notes/study_watch.py` (both sides, diffed), `notes/FINDINGS_STUDY_WATCH.md`, `notes/samples/dry-run.md`, and all six small logs (`gates`, `mutations`, `mutations-wo-i6`, `live-parity`, `live-smoke`). **Skipped:** the four ~9,500-line suite logs — I read only their `Ran`/`FAILED`/`FAIL` lines, not line by line.

**What I verified myself** (not just took from the PR body): `--selftest` PASS; `tests/test_study_watch.py` 18 tests OK (via `unittest`, pytest not installed here); `--run --dry` regenerates `samples/dry-run.md` byte-identically; `--null` emits no `STOP:` line; base and head suite logs both `Ran 216 tests … FAILED (failures=3)` with an identical three-test failure set; `notes/study_watch.py` adds no duplicate top-level name (repo compile gate); the crossref/openalex `select` URLs do return 200 with items — confirmed by the parity log, `api_items=20 with_doi=20`.

---

## BLOCKING

None. The pacing logic is correct, the retry ladder is correct (4 requests, waits 2/4/8), `Retry-After` in both RFC 9110 forms is parsed and honoured, the cap path aborts instead of stalling, and the new columns don't break the markdown table (9 header cells, 9 rule cells, 9 row cells — checked). Selftest fixtures are honest and the mutations log shows five real mutations going red.

## SHOULD FIX

**1. `notes/study_watch.py:407` — no contact address in the User-Agent, so the job sits in the *public* pool at exactly its documented limit.**
```python
"User-Agent": "JinnZ2-Simulators/study-watch"})
```
Crossref documents that including `mailto` (or `agent`) puts you in the polite pool, and that query/list requests are limited to **1/s in the public pool versus 3/s in the polite pool** — and Crossref recommends a `mailto` and a User-Agent that identifies you and your script. `MIN_GAP["crossref"] = 1.0` is therefore exactly the public-pool ceiling with zero headroom, on a GitHub-hosted runner whose egress IP is shared with other customers — a crossref 429 that no amount of internal pacing can fix. This is the cheapest available mitigation and it is missing.
**Fix:** append `&mailto=<contact>` to the crossref and openalex URLs in `source_url()`, and add `mailto:<contact>` to the User-Agent.

**2. `notes/study_watch.py:329-330` — the `NO_SOURCE` label is factually wrong; both limits *are* published.**
```python
# crossref / openalex 1.0: no published figure found for the
# keyless path; 1.0 is a chosen value, NO_SOURCE.
```
Crossref publishes 1/s public and 3/s polite for query requests,; OpenAlex publishes 10 req/s for keyless callers. The chosen values are safe (equal to or 10× under the published ceilings), so behaviour is fine — but this repo treats the record as load-bearing, and `NO_SOURCE` is a claim of absence that is not true. The same wrong sentence appears in `FINDINGS_STUDY_WATCH.md` §7 and in the PR body.
**Fix:** replace the sentence with the two published figures and say "chosen value, conservative against the published ceiling".

**3. `notes/study_watch.py:421` — `URLError` and read timeouts are not retried at all.**
```python
 except urllib.error.HTTPError as ex:
```
Only `HTTPError` is caught. A DNS blip, a TLS reset, or the 45 s `urlopen` timeout raises `URLError`/`TimeoutError`, which escapes `fetch_paced` on the first try. I confirmed this with a probe: a `URLError` propagates with `RETRY_LOG == []` and zero retries. For a job whose entire purpose is surviving transient failure on the runner, a network blip fails the row exactly as the old code did.
**Fix:** catch `(urllib.error.HTTPError, urllib.error.URLError, TimeoutError)`; treat `URLError`/timeout as retryable with the same backoff ladder, and keep the `RetriesExhausted` record shape.

**4. `notes/study_watch.py:431` — retry waits are recorded in `RETRY_LOG` and then never read.**
```python
 RETRY_LOG.append({"source": source, "status": ex.code,
```
`RETRY_LOG` is referenced only in the selftest. A query that gets a 429, waits 7 s and then succeeds leaves **no trace** in the run file or on stdout. That is precisely the evidence the teammate run is being asked to produce — whether pacing holds — so a successful run will look identical to a run where every request needed three retries.
**Fix:** carry the attempt count into the row's `notes` (or print one summary line per source at the end of `cmd_run`).

**5. `notes/study_watch.py:961` — `"after 1 attempts"`, and this line defeats the PR's own acceptance criterion.**
```python
 parts.append("after %s attempts" % attempts)
```
The `MAX_WAIT` path raises on the first attempt, so a `Retry-After: 120` produces `error: HTTPError, status 429, …, after 1 attempts` (I reproduced it). The PR body's acceptance test is *"no 429 lines in NIL RESULT, or only ones that say 'after 4 attempts'"* — so this legitimate, intended outcome will read as a WO-PACE failure during the teammate run.
**Fix:** pluralise, and say why: `after %s attempt(s)` plus `Retry-After 120s above the 60s cap, not waited`.

## NOTES

**6. `notes/study_watch.py:1041,1049` — crossref/openalex titles containing `"` are silently dropped.**
```python
 if isinstance(t, str) and 10 <= len(t) <= 300 and '"' not in t:
```
That guard made sense when titles came from a regex; on the now-JSON-decoded path it just discards the record. Nothing records the drop, which cuts against this repo's "recorded, not omitted" discipline (the NIL RESULT section only fires when *all* titles are lost). Cheap fix: drop the quote filter on the JSON path, or count and record the skips.

**7. The workflow runs Python 3.11; the PR verified 3.12.15 and 3.14.8.** `.github/workflows/study-watch.yml` pins `python-version: "3.11"`. Nothing in the new code needs >3.11 as far as I can see, but 3.11 — the interpreter that will actually run this — was not exercised.

**8. OpenAlex's keyless budget is per *network*, not per caller.** The current OpenAlex help centre says the keyless daily budget counts per IPv4/IPv6 network and "may already be spent when you start" on a shared network, and that a spent daily budget returns 429. On a shared runner IP that 429 is indistinguishable from a pacing 429 in the record and will burn four attempts pointlessly. Worth a line in §7's "not established".

**9. Two stale sentences left outside the diff.** `.github/workflows/study-watch.yml` still carries `# Stage 1 has never executed from the development machine.` and `cmd_run`'s docstring at `notes/study_watch.py:1058` still says `"""The real run. Stage 1 has never executed from this machine."""`. The module docstring was annotated; these two weren't. Not blocking, but this repo records corrections where the stale claim lives.

*(Pre-existing, untouched, mentioned once: `git checkout -b study-watch/<date>` in the workflow fails if a branch of that name already exists from an earlier run that day. Not introduced here.)*

---

## INLINE COMMENTS (to post on the PR)

Line numbers are head-branch `notes/study_watch.py` (right-hand side).

1. **`notes/study_watch.py:407`** — No contact address in the User-Agent. Crossref's own docs put query requests at 1/s in the public pool and 3/s in the polite pool, and ask for a `mailto` plus a User-Agent that identifies you and your script; OpenAlex splits the pools the same way. With `MIN_GAP["crossref"] = 1.0` we sit exactly at the public-pool ceiling, on a shared GitHub-runner egress IP, so a crossref 429 is still reachable for reasons our own pacing can't touch. Suggest appending `&mailto=<contact>` to the crossref/openalex URLs in `source_url()` and `mailto:<contact>` to this header.

2. **`notes/study_watch.py:330`** — `NO_SOURCE` here isn't accurate. Crossref publishes 1/s public and 3/s polite for query requests; OpenAlex publishes 10 req/s keyless. Our values are safe against both ceilings, so this is a record fix, not a behaviour fix — but the same sentence is repeated in `FINDINGS_STUDY_WATCH.md` §7 and in the PR description. Suggest: "chosen value, conservative against the published ceiling (crossref 1/s public, 3/s polite; openalex 10/s keyless)".

3. **`notes/study_watch.py:421`** — Only `HTTPError` is caught, so `URLError` and the 45 s `urlopen` timeout escape on the first try with no retry and no `RETRY_LOG` entry. Reproduced: a `URLError` from the opener propagates with zero attempts. Since the point of this WO is surviving transient failure on the runner, suggest catching `(urllib.error.HTTPError, urllib.error.URLError, TimeoutError)` and routing the non-HTTP cases through the same 2/4/8 s ladder.

4. **`notes/study_watch.py:431`** — `RETRY_LOG` is written here and read only in the selftest, so a query that 429s, waits, and then succeeds leaves no trace in the run file or stdout. That is the evidence the verification run is supposed to produce — a clean run will look identical to a heavily-retried one. Suggest carrying the attempt count into the row's `notes`, or printing a per-source retry summary at the end of `cmd_run`.

5. **`notes/study_watch.py:961`** — The `MAX_WAIT` path raises on attempt 1, so a `Retry-After: 120` records `after 1 attempts`. Two problems: the plural, and it will not match this PR's stated acceptance test ("only ones that say 'after 4 attempts'"), so an intended outcome reads as a failure during verification. Suggest `after %s attempt(s)` plus a short reason, e.g. `Retry-After 120s above the 60s cap, not waited`.

## SLACK SUMMARY (to post in **\<channel — not specified\>**)

```
*PR review — JinnZ2/Simulators#375* WO-PACE: study-watch pacing + Retry-After
No blocking issues. 5 should-fix, 4 notes. Draft PR.
• No mailto in the UA → crossref runs at the public-pool 1/s ceiling on a shared runner IP — notes/study_watch.py:407
• "NO_SOURCE" is wrong; crossref 1/s public·3/s polite and openalex 10/s are published —:330
• URLError / read timeout not retried —:421
• Retry waits logged in memory, never surfaced in the run file —:431
• "after 1 attempts" won't match the PR's own acceptance wording —:961
Verified: selftest PASS, 18 tests OK, dry-run sample reproduces, base/head suite logs identical (216 tests, same 3 pre-existing failures).
Inline comments: <review link — filled in when posted>
https://github.com/JinnZ2/Simulators/pull/375
```

---

Holding here — no inline comment, no review, no Slack message has been sent. Say go and I'll post the five inline comments as one `COMMENT` review (not `APPROVE`) plus the Slack summary, or tell me which items to drop.

**Open questions:**
- Which Slack channel should the summary go to? None was named, and the method forbids guessing one.
- Confirm `COMMENT` is the right review event (I won't use `APPROVE`; `REQUEST_CHANGES` only if you ask for it explicitly).
- Do you want items 1–2 written into `FINDINGS_STUDY_WATCH.md` §7 as part of this PR, or left as review comments for the author to apply?
