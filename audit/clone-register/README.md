# Clone register, 2026-12-31

Status: PROPOSED. written by: Claude (Anthropic family, self-report), co-authored, CC0. The change to the preflight
tool and the routine is G9 ground: it needs a G11 review by a family that is not Claude.

A loose clone is either a working clone whose history is not whole or not current, or a stray second copy of a
repository. Both are listed in [`register.csv`](register.csv), one row each: where, how deep, how stale, who reads it,
what it has read wrong, and what its numbers were counted on. UNKNOWN means the wrong readings were not established and
still could be. VOID means they cannot be: the clone is gone. Neither means clean.

**54 of 69 is what one surviving clone showed. It is not the size of the problem.** What most ended sessions miscounted is VOID.

## How this register's own numbers were counted

| numbers | counted on |
|---|---|
| every true count in the table below, the 1127 and 1114 merges, the 12 merges at 0 behind | one JinnZ2 clone made whole from the start; asked, it says not shallow |
| the wrong counts beside them | the clone as handed over, left shallow on purpose; `--depth` and `--shallow-since` clones made for the test |
| GitHub copies and shared files | 106 clones with whole history, made for this; each was asked and none is shallow |
| GitLab, in step and behind | GitLab's head commit, looked up in those GitHub clones. The GitLab copies were not cloned |
| 30 of 68; 11 behind | not counted here: reported by the sessions that hit them, each after it had a full clone |

No number of this register's own came from a clone that was found shallow and then repaired.

## The check

```
python3 tools/clone_check.py            is this clone whole and current? counts only if both
python3 tools/clone_check.py --fix      fetch what is missing, then count
python3 tools/clone_check.py --head origin/some-branch another-ref
```

```
FULL and FRESH      ->  behind, ahead and merge base are printed
SHALLOW             ->  NOT COUNTED, except 0: a tip found inside cut history is inside the whole history too
STALE or no answer  ->  NOT COUNTED, 0 included: the remote may have moved
```

It stands in three places so that a new session meets it: the top of `CLAUDE.md`, step 1 of `AGENT_ROUTINE.md`, and
inside `tools/agent_preflight.py`, which now says HOLD on a shallow clone or when the base could not be fetched.

## Where the shallow clones come from

```
new session ──> handed 3 repositories, all cut ──> git counts what is left ──> exit 0, no warning ──> a number in a report
add another ──> advised command is clone --depth 1 (cut, and one branch only)
```

## What a cut clone gets wrong

Measured on JinnZ2 main df0d5f0f, 69 open pull requests, the clone as handed over (153 of 3698 commits) against a whole one:

| reading | wrong on | direction |
|---|---|---|
| commits behind main | 54 of 69 | too low on this clone, every time |
| commits ahead of main | 50 of 69 | too high: 1 read as 1561 (PR 447), 2 read as 3279 (PR 75) |
| merge base | 50 of 69 | missing or wrong; git then says "unrelated histories" or shows conflicts that are not there |
| 0 behind | 0 of 2 | right |

- Too low is not a rule. With `--depth 300` at main cf17d03e, PR 447 read 2705 behind when the truth was 2134.
- A whole clone can be wrong too, if it is old. One triage report on 2026-12-31 gave six counts copied from old check
  logs as if they were current: 2 for a branch that was 147 behind, 13 for one that was 1103 behind.

## What the earlier claim said, and what held

The session that sorts the open pull requests reported 30 of 68 read too few behind, 28 of them by 11, with 447 and 66 far
off, ahead too high on 447, 75 and 66, and no merge decision changed.

- HOLDS: its own output shows it. A clone cut at 2026-12-10 gives the same pattern here: 30 wrong, 29 by 11, and 66 far off.
- NOT REPRODUCED number for number on 447: the result depends on where the clone was cut, and its clone is gone.
- HOLDS: the merges 1423, 1425, 1426, 1428, 1429, 1430, 1436, 1439, 1441, 1442 and 1443, and 1444 after them, were all 0 behind.

## Corrections to the brief this register was made from

These are faults in the brief, carried in from notes. They are not findings about the repositories.

- It called the repositories whose names end in a hyphen copies. They are the originals.
- It gave 22 as the number of GitLab copies. That number belongs to another list. Compared here: 66 public copies and 37 older private ones.
- It said a shallow clone reads too few commits behind. It can also read too many.

## Did a preflight ever run on a shallow clone?

- **On GitHub: no.** The workflow has fetched the whole history in all four repositories that have it, in every version since 2026-12-02.
- **By hand: yes, twice for certain.** The pull request session until 22:08 CST on 2026-12-31, and Perplexity's clone for WO-MOMRPULL1. Others: UNKNOWN.
- **It could pass when it should not.** Two cases, built and run on both versions of the tool:

| clone | old tool | new tool |
|---|---|---|
| shallow, with an unsigned commit past the cut, synced with main | PASS | HOLD |
| whole, main has moved, the fetch fails | G1=PASS | HOLD |

The gate on GitHub reads whole history, so neither case could reach main through it.

Anchor point: HOLD was chosen over a note beside PASS because callers read the exit code. The cost is that a network
failure now turns the check red. If that stops sound work, this is the choice to come back to.

The other three repositories carry the old tool. Nothing was changed there.

## Stray copies

```
GitHub   106 public repositories   no two share a commit, no forks: nothing to remove
GitLab    66 public copies         51 in step · 8 behind · 7 hold commits that GitHub lacks
          37 older private copies  all 37 main heads are already inside GitHub's history
```

Cleanest removal, if the owner wants one. Nothing was removed.

1. **The 37 older private copies:** they add no commit on main. Cost: a dated snapshot from 2025 goes, and so would any side branch, which was not read.
2. **The superseded duplicates among the 66:** save their own commits first. Cost: public links to them break.
3. **The rest of the 66:** keep. They are the second home of the record.

Deleting on GitLab is the owner's own step; no tool used here can do it.

## Found on the way, cause unknown

- 54 of 1127 merges into main since 2026-12-02 were behind main when merged, 18 of them on 12-16 and 11 on 12-17. GitHub's own check had whole history each time, so a cut clone does not explain them.
- 58 of 1114 merges carry a commit without the full trailer block. All 58 are from 12-05 to 12-14.

## Not checked

- The clones of sessions that have ended: the depth was not written down and the clones are gone.
- Clones on the owner's own devices, and clones other families hold now.
- Side branches of the 37 older GitLab copies, and copies outside GitHub and GitLab.
- History cut by hand with `git replace` or a grafts file: `clone_check.py` reads past it, the preflight does not look for it.
- Whether files in the other 105 repositories link to the GitLab copies.

## Run it again

```
python3 tools/clone_check.py --selftest                  11 checks: whole, shallow, stale, one-branch, cut by hand
python3 tools/agent_preflight.py --selftest              23 checks, the last 4 are these
git rev-list --left-right --count origin/main...<head>   on a shallow clone and on a whole one, then compare
```
