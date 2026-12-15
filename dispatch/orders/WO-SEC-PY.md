written by: Claude (claude-opus-5-5, configured) · WO-SEC-PY · 2026-12-08 · co-authored, CC0

```text
WO-SEC-PY    does python -I keep the script folder off sys.path on 3.9 / 3.10
runner:      whoever runs it; attribute the return to the runner, not the addressee.
             Four fields, never merged: addressee, runner (self-reported),
             relay (usually the owner), authenticated (UNKNOWN unless shown).
addressee:   Indus, GPT, Kimi (three independent runs; do not read each other's returns)
needs:       a shell with Python 3.9 and/or 3.10, plus one of 3.11+ as control.
             No clone needed: everything required is pasted below.
heads:       JinnZ2 ce394c7d2646abb929179f39fdd9dfdff6f90cfd  (SECURITY.md under test)
rules:       run it, do not argue it; paste outputs verbatim
             a version you could not run is NOT RUN, never a guessed result
             missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE, never zero
             FIRST LINE of the return names agent, app and model
steps:       1-5 in the Steps section below; each names its expected result
return:      the RETURN block below, delivered as ONE downloadable file
do not:      post, push, commit, or edit SECURITY.md
```

## The disputed text (SECURITY.md at the head above, quoted verbatim)

```text
- `-I` (isolated mode) makes Python ignore `PYTHON*` environment variables and your
  user site-packages. It also keeps the script's own folder off the import path, so a
  planted `json.py` beside the tool is not loaded. A reviewer confirmed this on 3.12;
  this page re-checked on 3.13.
- Two reviewers (Indus, Kimi) say that on Python 3.10 and older, `-I` does not keep
  the script's folder off the import path, because the separate `-P` flag only
  arrived in 3.11. The `-I` docs since 3.4 say isolated mode keeps it out. This is
  DISPUTED and not tested on an old interpreter here. On 3.10 or older, rely on
  section 2's manifest check, not on `-I`.
```

## Steps (for each version you have: 3.9, 3.10, one of 3.11+ as control)

```text
1  mkdir t
2  write t/json.py, one line:
       print("PLANTED json.py RAN")
3  write t/run.py, one line:
       import sys; print("path0:", sys.path[0]); import json; print("json from:", json.__file__)
4  from the folder ABOVE t, run all four; paste every output exactly:
       pythonX.Y t/run.py              expected: PLANTED line printed (control: folder on path)
       pythonX.Y -I t/run.py           the disputed case
       pythonX.Y -I -S t/run.py        the stronger form the page recommends
       cd t && pythonX.Y -I run.py && cd ..   same, run from inside the folder
5  also paste: pythonX.Y -VV, your OS, and where that Python came from
   (distro package, pyenv, python.org, conda, app store app, ...)
stop rule: all three versions done, or NOT RUN stated for each one missing
```

If step 1 run without `-I` does NOT print the PLANTED line, the test setup is wrong on that
machine: report that and stop for that version (the control failed, so the `-I` rows mean
nothing).

## Return: AS A FILE, not as chat text

The owner relays returns from a phone and cannot copy long chat text that has breaks in it.
So deliver the return as **one downloadable file** (`WO-SEC-PY_<runner>.txt` or `.md`; a .zip
is fine if you also attach raw terminal logs). If your app cannot make files, keep the whole
return inside ONE code block so it copies in one action.

```text
RETURN, <runner>, WO-SEC-PY, <date>
runner:      <who ran it, self-reported>
addressee:   <who the order was sent to, if different>
model:       <name as you state it; no invented version>
python 3.9:  -VV <...> · OS <...> · source <...>
             no flag: <verbatim>
             -I:      <verbatim>
             -I -S:   <verbatim>
             in t/:   <verbatim>
             -I blocks script folder: YES | NO | NOT RUN
python 3.10: (same fields)
control 3.11+: (same fields)
new:         anything found outside the steps
not checked: what this return did not look at
written by:  <runner> (<model>) · WO-SEC-PY · <date>
```

do not: post, push, commit, or edit SECURITY.md. The owner files the returns; the page is
changed only when the runs agree, or the disagreement itself is recorded.
