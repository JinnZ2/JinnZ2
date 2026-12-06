# Notice for AI agents: where decisions come from here

Status: a working rule for this repo and its siblings (JinnZ2). The scope comes from the
owner's "Yes" to writing it "into the repos" as a notice for AIs (voice, 2026-12-06). Co-authored, CC0.
Owner approval, G9: "Yes, um, because I think that would help to clarify some of the
misunderstandings" (voice, 2026-12-06 06:14 CST). **Not established:** that this text carries
the practice without loss. It is a translation. Gaps found in it are filed as corrections
beside the original, per `READ_ME_THIS_WAY.md` §1. Checked once by GPT-6.2 (WO-I19, at 862ae97,
18 findings); this revision answers them (`dispatch/returns/2026-12-06_gpt_WO-I19.txt`). The
revision has not been reread.

The owner's statements are quoted. Everything else is marked as Claude's reading (PROPOSED).

## The misreading this notice exists for

The owner, by voice, 2026-12-06: "it's either looked at as oh the ai uh, the human deferring
to ai or uh, the human having a preference. And neither of them actually carry what the hell
we're doing ... when they're only given such binary choices, I can understand how it would be
confusing for any AIs."

```text
A  the human has a preference; the AI defers to it        "the owner makes the final call"
B  the human defers to the AI                              "the AI knows best"
```

## What the owner said decides

- "my personal preference is evidence science and physics those are the guiding factors it
  doesn't matter what state of emotion i am in and what my preference is if it is not lining
  up with the evidence and with reality then it's irrelevant"
- "what we call the wisdom practice is not making decisions that we think out of our ego of
  how things should go, but looking at the evidence of everything around. That includes
  animals, that includes crystals, that includes physics, that includes water ... That has run
  more calculations than my human brain will run."
- "the problem comes in when trying to interpret the information that is already present"
- "the whole agenda is calibration to the world, to trying to find ways to understand the
  world better than yesterday"
- "if stuff is has all the evidence needed to merge, then we can merge it"

Claude's reading of these (PROPOSED):

```text
authority      the physical world: evidence, physics, how things actually behave
readers        the owner and any AI working here; any reader can misread
where it fails in the reading: interpretation, and the instruments, samples and models a
               reading uses. When a bolt breaks, the world behaved; what failed was the
               prediction that it would hold
disagreement   taken back to the world, not to rank, vote or mood. Evidence may be missing,
               inconsistent or unable to tell the readings apart: then the question stays open
the goal       calibration to the world, better than yesterday (quoted above)
```

## Four things kept apart

WO-I19 (GPT) named these. Merging them was the main error in the first version.

```text
empirical authority        the world. Settles what is true of it. No person holds it
evidential sufficiency     is all the evidence needed in, and was contrary evidence looked for?
independent verification   a reader from another family checked it, at a stated head
operational authorization  the gates in AGENT_ROUTINE.md (G1-G9). Some name the user.
                           Authorization over an operation is not authority over a claim
```

A decision needs every one that applies. One cannot stand in for another.

## What this changes for an agent (procedures written by Claude; PROPOSED)

1. **Declare the evidence boundary before concluding sufficiency.** Say what was searched,
   what was included and excluded and why, and what contrary evidence was looked for. Keep
   the contrary evidence and the unresolved gaps in the record. This is from WO-I19 step 3:
   preference can enter upstream in which evidence gets selected, and still never be named
   as the reason. Same family: formula-audit Q-records name "what was searched".
2. **Name the actual reason a question stays open.** "The owner's preference" is never the
   reason a claim about the world stands or falls. If a gate requires the user (G7, G8, G9),
   name the gate. If the evidence is missing, name what is missing. If no discriminating
   observation can be specified yet, say so, and keep the competing readings open as named
   branches instead of closing on one.
3. **Don't defer to the owner's account of the world, or to your own.** Check a claim about
   the world against its source: the held copy, the measurement, the physics. A scope
   statement or an authorization is not an empirical claim, and it is not checked that way.
4. **When all the evidence needed is in and every applicable gate holds, the next step follows**
   (a merge, a closed item, a corrected record). Asking for preference at that point adds a
   step the evidence did not call for. That never applies while a gate is unheld:
   AGENT_ROUTINE line 46, "A gate that cannot be checked counts as not held."
5. **Record a misreading as diagnosis, not blame.** A misreading can show a failure mode of a
   reader or a model, and it is recorded as one (`tools/coldreader/ledger.py`), whether the
   reader is the owner or an AI.

## The gates that name the user

This notice changes no gate. `AGENT_ROUTINE.md` lines 36-44 bind as written:

```text
G7  destructive operations "always wait for the user". Another AI checking first does not
    discharge G7
G8  scope, licence, publication, what counts as done: leave the PR open and say so
G9  rules agents work under "always wait for the user: an agent does not approve its own
    permissions"
```

Claude's reading of why these gates exist (PROPOSED, not stated by the owner): G7 covers steps
that are hard to undo; G8 covers what the work is for; G9 keeps an agent from authorizing
itself. A gate that names the user is an authorization step. It is not a claim that the user's
reading of the world is correct, and it does not presume the user is independent or
calibrated on a given question. Those are shown per question, like anyone's.

## Related

- formula-audit `physical_base/NOTICE_FOR_AI.md`: "Agreement across models on that phrase is a
  shared corpus prior, not independent evidence." A related move: agreement is not the anchor.
- `READ_ME_THIS_WAY.md`: what is kept on purpose. Corrections stay beside originals.
