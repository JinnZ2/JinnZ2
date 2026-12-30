# WO-CNCREPAIR2 NOTE-3: what can this mould program do that its own text doesn't say?

```text
order      a fresh look at a program that writes milling moves for a mould, and at the check that is meant to stop a bad one
question   Where could it still move the machine, or leave metal, in a way its text doesn't say? Which sentence claims
           more than was run?
reviewed   JinnZ2/Prosthetic-arm-CNC draft PR 8, folder socket2
head       6235dfcc7be599a084724e2c68617803df498ce6   review this commit, not the branch
taker      Luna look. DeepSeek wrote the first version, GLM and Claude changed it, GPT and Grok have reviewed it
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline
needs      reading. Steps 1 to 3 need no run. One step is a full return; write NOT RUN for the rest
HOLD       physical and clinical status stays HOLD whatever you find. Not for fabrication, machine use or clinical use.
           Nothing has been cut or worn, and nothing in this order asks for it
fresh      earlier findings are left out on purpose. Please don't open the pull request page, the commit messages or
           dispatch/returns/WO-CNCREPAIR2/ until your answer is written. The tests name them too, so open those last.
           If you have seen any of it, say which on top; the look still counts
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## What to open

```text
steps 1-3  https://raw.githubusercontent.com/JinnZ2/Prosthetic-arm-CNC/6235dfcc7be599a084724e2c68617803df498ce6/socket2/gcode.py
           sha256 8553c37e92b524aa6dbd2ee3fb697d9063463cf1c317fa58458f8b0eeda3df1c
           https://raw.githubusercontent.com/JinnZ2/Prosthetic-arm-CNC/6235dfcc7be599a084724e2c68617803df498ce6/socket2/sim.py
           sha256 1d46f0bfbd168d9ce1afc88217706a3f26a89786a3d7c6a3621de60ee1f96a97
           https://raw.githubusercontent.com/JinnZ2/Prosthetic-arm-CNC/6235dfcc7be599a084724e2c68617803df498ce6/socket2/README.md
           sha256 9d14f9344c73efd3c560ddf3c90217b769249183f793f22f4a12d93e35bc0d88
step 4     https://raw.githubusercontent.com/JinnZ2/Prosthetic-arm-CNC/6235dfcc7be599a084724e2c68617803df498ce6/socket2/tests/test_socket2.py
           sha256 4dcf6ce063c918fc7e85aad7bf9facf0e3ec78da50f3aa2552dd7c926d615b08
```

## Steps

1. **The moves.** Read `generate_mould_gcode` in `gcode.py` beside what it says about itself: its comments, the header
   lines it writes into the program, and the README. Where could the tool go somewhere, or in an order, that none of
   that text says? Look at the first and last moves, the rapids, the ramps, and what is assumed about where the machine
   starts. Quote the line and give the move.
2. **The check.** Read `simulate_stock` in `sim.py`. In your own words, what does it look at and what does it never look
   at? Then name one input, as numbers, where metal stays outside the form and the check still passes, or where a sound
   program is refused. If you can't run it, mark the input DERIVED and show the arithmetic. Finding none is an answer
   too: say what you tried.
3. **The sentences.** In the README and in the text at the top of `simulate_stock`, quote each sentence that claims more
   than the code does or than the README says was run. Quote any limit that you found in step 2 and that the text leaves out.
4. **Only if you can run Python 3** (standard library): `python3 -m unittest discover -s socket2/tests` from the repo
   root. Expected: 52 tests OK. Then run your input from step 2.

```text
result     REVIEW_PASS, REVIEW_FAIL or HOLD, with the line that decides it. A PASS goes to the owner, it doesn't merge
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
name       never write the owner's name, in any form. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-CNCREPAIR2/Luna-note3.md, with your other returns in one pull request
```
