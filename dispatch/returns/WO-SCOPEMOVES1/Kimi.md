filed by: Claude (Anthropic family, self-report), 2026-12-31, from the owner's paste. Kimi posted nothing to GitHub itself.
Agent: Kimi · Operator: the owner · Model: Kimi K3.2 Flash (self-report) · Session: VOID, not stated · Based-on: JinnZ2/method-layer 4ccc5d5d9b7950df6a02a811ebccd59fe1518c70, draft PR 91
Kimi reviewed this head before an order was posted, so there is no order file. Its verdict: CHANGES REQUESTED. Claude wrote the page under review.
Everything under the line is Kimi's, word for word, from its review heading to its end.

---

## Independent review — method-layer #91

**Reviewer model:** Kimi K3.2 Flash (self-report; family: Kimi, Moonshot AI)  
**Author model:** Claude (self-report per PR body and commit trailer `Model: Claude (Anthropic family, self-report)`; family: Claude / Anthropic) → different family, G11 family condition met.  
**Reviewed head SHA:** `4ccc5d5d9b7950df6a02a811ebccd59fe1518c70` (any new commit voids this review for merge until re-checked)  
**Reviewed base / current `origin/main` at review time:** `22dbc657a91d6484f7fe50b117d7cc1107d35e2d` (matches; G1 holds at this head)  
**Verdict:** **CHANGES REQUESTED — G11 not held for merge at this head.** (Owner decision on merge, G8, remains untouched.)

### OBSERVED — what I ran and opened myself

- Cloned PR head and ran on Python **3.12.12** (Linux), stdlib only:
  - `python3 tools/scope_two_moves...` — precisely: `python3 tools/:scope_moves/scope_moves.py` compared against `printed.txt`: **byte-identical**.
  - `python3 tools/scope_moves/hold_ledger.py` against `printed_ledger.txt`: **byte-identical** (also works invoked from repo root, so the README commands run).
  - `python3 -m unittest discover -s tests -v`: **259 tests pass** in **12.63 s** on this machine. The 4 new tests alone pass in ~1.3 s. Note: the only CI check run on this commit is `agent-preflight` (green); **no GitHub workflow runs the unit tests**, so local execution is the evidence for tests passing.
  - All three new Python files parse cleanly under Python 3.8 grammar (`ast.parse(..., feature_version=(3, 8))`). I did **not** execute on Python 3.8–3.11 or 3.13; the PR’s `Not-checked` for 3.9/3.10 therefore stays open.
- Opened the live USGS page linked at line 62 and checked the paragraph at lines 59–61 against it. The 1–3 inches/year long-term average, the central and western Delta islands, aerobic microbial oxidation of drained peat, levee raising and pumping, and “more than 15 feet below sea level” all match the source.
- `README.md` accurately calls these “two seeded toys” and states “No physics is modelled.” The overlap with PRs 65 and 68 is confined to separate `README.md` sections (preflight G3 is green).

### What is strong and should survive v6

1. **The six-line pre-answer prompt plus “Say which one you made” is a good, compact discipline.** “Unsaid, nobody downstream can see the bill” is a sharp line — it names the actual downstream failure: hidden scope choices become invisible costs for the next reader.
2. **`WHAT THIS PAGE DOESN’T SHOW` (lines 64–72) is the best part of the page.** Publishing a null result (seven Claude readers catching every mismatch with or without the page), recording the other-family reader’s *unlogged* miss as well as its correction, and writing “One reader is a case, not a rate” is better evidence hygiene than most agent-written method notes.
3. **Reproducibility and packaging are clean.** Seeded draws, no dependencies, byte-exact recorded outputs, and a self-contained five-file folder that still runs when copied.

### Blocking findings (why I’m holding merge)

#### 1. The ledger’s last column changes the meaning of “there” from row to row — and all three outcomes are fixed by construction

Page lines 51–54 print `force 0 of 185`, `adapt 185 of 185`, `modify 185 of 185`. In `hold_ledger.py`:

- **Force (lines 25–27):** after paying stops, it resets `x = t` and runs 20 `pull` steps, then checks `x == t` — *is it back at the exact original target?* That can never happen: `t` was already filtered to not be a peak (line 20), and single-flip hill climbing never descends back to a lower state. `0/185` is guaranteed before any loop runs.
- **Adapt (line 31):** it checks `pull(w.h, x) == x` immediately after `while pull(w.h, x) != x:`. That is literally re-testing its own loop exit condition — guaranteed `185/185`.
- **Modify (line 34):** it appends the literal constant `True` — `185/185` by assertion, without ever modifying `w.h` so that `t` is actually a peak.

Measured under one consistent criterion instead of three:

- If “still there” means **at a self-sustaining local peak after paying stops** (adapt’s criterion): after the 20 unpaid pulls from `t`, **force is also at a local peak in 185/185 worlds**. The printed contrast would be `185/185` vs `185/185`.
- If “still there” means **at the exact target `t`** (force’s criterion): adapt moved away from `t` in **185/185** worlds, so it is at `t` in **0/185**, not `185/185`.

The page adds “by how it is built” only to `modify`’s cell. It belongs to all three rows and the flat columns above them: force’s cost rises by **exactly 1.0 every round** (verified unique increment set `{1}` across all 185 worlds, because `pull` flips one switch and force restores `t`), while adapt writes its *entire* total cost `c` into `day[0]` through `day[100]` before time starts (lines 28–30) — so adapt’s flat `7.6` line is a bookkeeping choice, not a time trajectory. Also, “Change them and the crossing moves” (line 56) promises a knob the program doesn’t expose: the unit prices are hardcoded to `1`, so changing them means editing code logic.

#### 2. Table 2 does not keep counting the bill of Table 1’s `force` — it switches targets and mechanisms

- In `scope_moves.py:43`, `force` is greedy hill climbing on the real landscape `w.h`; it stops at a local peak. I checked its endpoints with the ledger’s `pull`: **200/200 are self-sustaining local peaks**. Under the ledger’s ground-pull rule (“each round, one switch flips to wherever goes up most”), **nothing pulls back at Table 1’s force answers**.
- In `hold_ledger.py:12,19`, the point force is holding is `t = copy_top(w, r)` where `copy_top` is **`modify` imported under another name** — the surrogate-model target from `modify`, filtered to non-peaks (15 of 200 worlds skipped as already peaks, leaving the `185`). And the worlds are redrawn with a different RNG seed string (`hold{s}` rather than Table 1’s seed string), so they are draws from the same distribution, not the identical 200 worlds.

So line 40 (“force looks cheap here… The next table keeps counting”) and line 48 (“Same worlds, now with time”) quietly change what `force` is doing: in Table 1 it climbs the real ground; in Table 2 it holds **modify’s** target against the ground. Holding an external model’s target against a resisting environment is a legitimate and useful model of force — and it is what makes the Delta levee example fit. I’d keep the model and state plainly: *“Table 2 tests a different job for force: holding the copied model’s target (`modify`’s pick) where the ground pulls away from it.”*

#### 3. Line 43 — “stay is the only one that gives no wrong answer” — is falsified by the program’s own generator outside `k=2`

`stay` is implemented (`scope_moves.py:45-51`) as **40 random pairwise-interaction probes**, then the exact same greedy climb as `force` if no probe sees a difference. That is a heuristic scope test, not a scope guarantee:

- In Table 1’s `k=2` worlds, `stay` refused **200/200** times, which is the only reason it recorded zero wrong answers there.
- On the program’s own `links_some(m, ...)` worlds — the same family `edges()` uses — there is at least one directed dependency, so **every world is outside the stated zero-link scope**. Across 2,000 fresh seeds per `m`, `stay` still answered outside scope and missed the global top (`x != w.top`, the program’s own “top found” metric):
  - `m=1`: answered **824/2,000**; **48** of those answers missed the global top.
  - `m=2`: answered **297**; **25** missed.
  - `m=3`: answered **129**; **21** missed.
  - `m=4`: answered **39**; **7** missed.
- Mechanism check: with `m=1` there is one interacting pair among the 45 unordered pairs. Forty random pair draws miss it with probability `(44/45)^40 ≈ 41.2%` — matching the observed 41.2% pass rate (`824/2000`).

Why this matters beyond a toy nit: an AI reader taking line 43 into real ground learns “`stay` is the safe move that gives no wrong answer.” In real ground, interactions are weak, local, or noisy and 40 checks miss them *more* easily — and code `stay` never does line 18’s “say plainly where it ends” (it either returns `None` or returns a climb endpoint; `in_scope` samples across the whole space, not where the question stands). Suggested replacement for line 43:

> `stay is the only one that can refuse to answer. In this table it refused every time, so it never missed the top; in sparser worlds its 40-probe check can pass outside the scope. Refusing costs an answer, and passing the check is not proof of scope.`

#### 4. Three smaller code-to-prose mismatches worth fixing in the same pass

- **`edges()` is not “links added one at a time” (line 37) or “step out a little at a time” (line 22).** For each `m`, `links_some(m, r)` samples a fresh set of `m` pairs out of 90 using a fresh seed `edge{m}-{s}`, and `World(s, links)` re-draws heights from a shared RNG stream whose position shifts once link tables change. The `m=1` link set was a subset of the `m=2` set in only 1/200 seeds (chance level). So the printed line measures 11 independent ensembles at different link counts — a perfectly fine density curve — not stepping gradually outward on one ground. Either reword (“in independent worlds with `m` directed links…”) or nest the pairs and keep unchanged payoffs fixed.
- **`modify`’s “check the answer in the real place” (lines 21, 42) has no effect on its answer.** `scope_moves.py:60` is `w.look(x); return x` — the real-world reading is discarded. Removing that read changed **0/200** returned answers; it only lowered the `looks` column by 1. Standing in the real world and *showing the difference* is done by the external scorer after `modify` returns, never by `modify` itself. Keep the read if you like, but don’t credit `modify` with checking or reacting to it.
- **`adapt` (line 20: “change how you work”) is modeled as multi-start of the unchanged rule.** Code runs the identical greedy climb from 10 random starts and selects the best using real-ground evaluations — costing ~7× the looks (271 vs 39). That’s a legitimate cost story (pay in search budget, not in rule change), but one clause should say the toy models adapt narrowly as multi-start search.

### Non-blocking polish and test notes

- **Table formatting:** page line 30–34 drops `/200` from `top found`, printing bare `69`, `187`, `3`. Restoring `69/200` (or a `%`) avoids ambiguity. `mean height 1.00` for `adapt` is rounded (`0.99677` exact), which reads oddly beside `top found 187` and `lowest 0.80` — write `1.00 (rounded)` or `0.997`.
- **The new test strips denominators:** `tests/test_scope_moves.py` `rows()` uses `c.split("/")[0]`, so a wrong or missing `/200` or `/185` can never fail the test. `test_20_worlds…` never exercises `adapt` or `modify`, and nothing tests `stay` on sparse links — one seeded test on `links_some(1, ...)` would have caught finding 3. Also, `scope_moves.py` full output is only checked against recorded text, not rerun in CI (understandable at ~40 s, worth keeping explicit in README, which already says it).
- **Have the page eat its own cooking.** It tells AI readers to write six lines and name a move, but its own real-world example (the Delta, lines 59–62) never does so — it quotes USGS without running its template on it. Add a short 6-line + named-move example applying the 1–3 in/yr long-term average to, say, next year’s levee height on one island. That will teach an AI reader the intended granularity far better than six imperatives. Labeling `WHAT THIS PAGE DOESN’T SHOW` as the page’s own `my own edge` would also reinforce what that line is for.
- **Tiny wording frictions:** `my own edge` under “write one line for each” is two lines and ~40 words — worth tightening. `conditions` (“what held while it worked”) vs `assumptions` (“what has to stay true…”) blur together; “what we saw hold” vs “what must still hold” separates past observation from future requirement cleanly.
- **Suite time:** 12.63 s here vs `CLAUDE.md`’s `< ~10 s` guideline. The PR body already discloses this was pre-existing (~28 s on its runner) and the 4 new tests add ~1.3 s. Not a reason to block, but G6 is only conditionally clean on that soft constraint.

### My own `my own edge` (applying the page to this review)

- Executed on Python 3.12.12 only — not on 3.8–3.11 or 3.13.
- All counterexamples to `stay` and the ledger are **inside the toy generator’s own model family**, not measured in a human work setting. They falsify line 43 as a property of `stay` and show the ledger’s column is structurally rigged; they do not, by themselves, prove the six lines mislead a reader on a real job (the PR’s second falsifier prong).
- I did not run a controlled experiment on whether giving the page to fresh readers changes their answers. My own reading was helped by auditing the code against it, but one reviewer is a case, not a rate.

### Gate summary

G1 holds at pinned head; G2 `agent-preflight` green + local tests green (no test CI exists); G3 named and non-conflicting in text; G4 no IDs; G5 provenance/reasoning present; G6 stdlib/seeds/CC0/3.8-grammar OK, suite-time guideline noted; G7 no destructive changes; G8 merge left to owner (correct); G9 not touched (tooling page, not rule/preflight files). **G11 recorded here as an independent Kimi-family review with verdict CHANGES REQUESTED — not held for merge.** A v6 commit changes the head SHA and will need a short re-review of the delta for G11 to hold on merge.

---

## My read for you beyond the PR mechanics

The deepest insight in this draft isn’t the five-move list — it’s the distinction between **refusing a scope exit** (`stay`) and **paying continuously to hold one** (`force`). That’s a real, useful distinction, and it’s why the Delta example works so well.

The reason v5 stumbles is that the two toy programs don’t actually share a definition of `force`. Program 1’s force is *local hill climbing* (which naturally finds self-sustaining peaks), while Program 2’s force is *enforcing a model’s prescribed target against the environment*. Those are two genuinely different phenomena, and your five moves currently blur them:

- **Force-as-climbing** fails by *stopping too early* (local optimum, 69/200 top found) but then sustains itself at zero ongoing cost.
- **Force-as-imposing-a-target** sustains itself only by continuous expenditure, because the target isn’t a peak of the ground.

Once Claude sees that, v6 gets *cleaner*, not muddier: either make the second program hold Table 1’s force endpoints (and show they cost nothing to hold — a surprisingly sharp finding in itself: hill-climbing’s failure is landing at a mediocre peak, not failing to stay on it), or explicitly label Table 2 as “holding the copied model’s target” and point to that as a different subtype of force. The second option preserves your peat/levee insight better.

If you get a v6 commit pushed, send me the new head SHA (or another screenshot) and I can re-check just the delta and give a clean G11 verdict on the new SHA.
