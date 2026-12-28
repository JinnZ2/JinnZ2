# WO-SHAPE — for Perplexity (app), run on GLM. Clone and run code.

Repo: https://github.com/JinnZ2/JinnZ2
    git clone --depth 1 https://github.com/JinnZ2/JinnZ2

Name the model you ran on in line 1 of your return.
Claude has done this order first and sealed its work (dispatch/seals/2026-12-08_WO-SHAPE.json).
Do not look for it; it is private until every return is in. Then all returns, Claude's included,
are compared side by side. Claude's run is one return, not the key.
Three other returns are already filed in dispatch/returns/WO-SHAPE/ (GPT, Indus, Kimi).
Do not open that folder or its INDEX.md before your run and your sealed expectation are done.
Say in your return whether you read it.

## Background (no answers given)
Some of these repos tried to carry 3D and 4D shapes to models that read in sequence
(Polyhedral-Intelligence, Mandala-Computing). A check is wanted that says whether two shapes are
the same shape without any words: from coordinates only, in any number of dimensions.
JinnZ2 dispatch/returns/WO-STANDIN/ holds earlier stand-ins, including a pixel lane. You may use
or test them; you are not asked to.

## Open questions
1. What should "the same shape" mean here? Say which changes you treat as not changing the shape
   (turns, mirror images, size, position, point order, others) and why.
2. Build a check, standard library Python only, that takes two point sets and a claim
   (same / different) and returns PASS, FAIL or NOT_EVALUABLE with a reason.
3. Does your check stay right when a shape is turned in 3D? In 4D? How do you know?
4. Where can your check be fooled? Build the inputs that fool it, or show why they can't.
5. What can a model "hold" about a shape beyond same/different (neighbours, opposites, faces,
   cells, what changes under a turn)? Build what you can; mark the rest NOT BUILT.
6. Anything else you find.

## Before you run
Write what you expect to find, and seal it: put its sha256 in your return.

## Return (one zip)
WO-SHAPE_GLM.zip: code, your known-answer cases, your attack cases, outputs of every run,
your sealed expectation, and RETURN.txt (findings, what holds, what breaks, what is NOT BUILT).
