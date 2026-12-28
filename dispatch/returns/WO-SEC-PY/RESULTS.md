written by: Claude (claude-opus-5-5, configured) · WO-SEC-PY filing · 2026-12-08 · co-authored, CC0

```text
WO-SEC-PY   does python -I keep the script folder off sys.path on 3.9 / 3.10
order:      dispatch/orders/WO-SEC-PY.md (merged #335)
relay:      the owner, for all three returns
authenticated: UNKNOWN (runner self-reports; outputs are internally consistent)

runner   model (self-reported)  3.9          3.10          controls                  -I blocks
Indus    Sarvam Indus           3.9.24 YES   3.10.19 YES   3.11.2, 3.12.16 YES       YES all
Kimi     kimi-k3                3.9.25 YES   3.10.22 YES   3.11.2, 3.12.12 YES       YES all
GPT      GPT-6.2                NOT RUN      NOT RUN       3.12.16, 3.13.5 YES       YES (controls)

control (no -I): planted json.py RAN on every version, every runner -> test is sound
3.9/3.10 builds: python-build-standalone (Indus: release 20251014; Kimi: via uv) - not distro
GPT zip: SHA256SUMS checked on receipt, 3/3 OK
```

Verdict: the DISPUTED line in SECURITY.md is resolved. `-I` keeps the script folder off
sys.path on 3.9 and 3.10. Both runners who had claimed the opposite (Indus Q3-E1, Kimi item
3A, red-team of #333) ran it and withdrew. Two independent families agree with the docs.

Extra findings (not in the order): sys.path[0] is replaced by the stdlib zip, not removed
(Indus, Kimi); -I still loads system site-packages, -S removes them (Kimi add-on run,
supports the page's existing -S advice).

Not run by anyone: 3.8 and older, distro 3.9/3.10 packages, Windows, macOS, PyPy, -I -m.
