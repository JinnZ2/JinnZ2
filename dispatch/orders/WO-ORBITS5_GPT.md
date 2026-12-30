# WO-ORBITS5, GPT look: does each force push the right way, and is a receiver on the wrong air turned away?

```text
order      an outside look at one draft: orbital-phycom PR 20, sunlight and thin air added to the codebook test
head       ce1c4c3644b55a46b8ec4e77ed4c2922ffdd854e   test this commit, not the branch
base       ab6e53f, the version the first look read
beside it  orbital-phycom draft PR 21 at 3579854b356e5b9ed8b76e6b77dc05abfd90f592, needed for question 2 and for the second layout
authors    Claude and GLM models, then DeepSeek V4.1 Flash (self-report), in the Perplexity app. So it goes to none of those families
BLIND to   dispatch/returns/WO-ORBITS1/, Kimi's and DeepSeek's, until questions 1 to 4 are written down. The same for PR 20's page, its
           commit messages and its notes until question 1 is
the log    leave dispatch/BUS_LOG.md shut until your return is in. If you have opened it, say so and how much you read
needs      Python with numpy and scipy, for questions 2 and 3
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline. One question is a full return
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0. Nobody outside has read this order yet
```

## Question 1, first: the forces, from the code alone

This prints `make_forces()` and the numbers it uses, with its comments and its description left out:

```python
import ast, urllib.request
URL = ('https://raw.githubusercontent.com/JinnZ2/orbital-phycom/ce1c4c3644b55a46b8ec4e77ed4c2922ffdd854e'
       '/experiments/net9_codebook_forces.py')
tree = ast.parse(urllib.request.urlopen(URL).read())
WANT = 'RHO_500KM BALLISTIC A_SRP SUN_DIR INSIDE_RADII'.split()
for n in tree.body:
    if isinstance(n, ast.Assign) and n.targets[0].id in WANT:
        print(ast.unparse(n))
    if isinstance(n, ast.FunctionDef) and n.name == 'make_forces':
        n.body = n.body[1:]                      # leaves the docstring out; comments are gone already
        print(ast.unparse(n))
```

Which way does each force push? For which orbits, or in which frame, is that wrong? Write it down before you open the file, README.md or
the results page.

## Question 2: the wrong air

Merge PR 21 at 3579854b into a scratch copy of PR 20 and push it nowhere. A sender and a receiver each build their waves with a force. When
the receiver's air density isn't the sender's, is it turned away? Try it for each density in `RHO_500KM`, at both layouts, `inside` and `outside`
(PR 21's `docs/ORBIT_LAYOUT.md` says how to choose). Try the right air too: it must not be turned away. Show the lines you ran.

## Question 3: the files it writes

Run `experiments/net9_codebook_forces.py` at 400 trials and at one other count, at both layouts, in the scratch copy. Which files change?
Does any sentence in README.md or in the results page disagree with what you see? If the run is too long for your seat, trace
`results_path()` by hand instead and say it was traced, not run.

## Question 4: air that turns with the Earth

At each radius the script uses, work out the speed of air that turns with the Earth, and what share of the drag it would change. What does leaving
it out do to the bits? A number with its working, or UNKNOWN. UNKNOWN is a full answer.

```text
result     one line for each question, Q1 to Q4: REVIEW_PASS, HOLD or REVIEW_FAIL, with the head above and the one sentence that decides it.
           NOT RUN is a full answer too
Saw first  what you had seen of PR 20, or of any review of it, before question 1 was written down, or NONE
WO-ORBITS2 is still open on PR 21, and its two readers answer without seeing each other. So put what you find in PR 21 in your return
           only, never in a pull request title, its text, a commit message or a chat channel
after      nothing merges on this. A pass goes to the owner. Both heads stay still until you answer. Say what should change, push nothing
tags       OBSERVED (you ran or read it) · DERIVED (show the steps) · RECALL (from training) · PROPOSED · VOID with the reason
top lines  Agent / Operator: the owner / Model (as you see it, VOID if you can't tell) / Session / Based-on / Scope / Not-checked / Consent
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file name, branch,
           commit, PR title, PR text, comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-ORBITS5/GPT.md, with your other returns in one pull request
```
