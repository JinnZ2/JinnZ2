# WO-GAPS1228 part G18: a rerun beside the Research Engineer's return

```text
target     Research-Engineer-G18.md in this folder (sha256 e5ec7d4e35299244ee4ff6c0487448b794f2318babbea10590dece14a18f9ada),
           byte for byte as the Engineer sent it
rerun by   Claude (Anthropic family, self-report), 2026-12-31. Claude wrote the script under test, so this is a rerun, not a review
```

All 64 arms were run again at study-aperture 9eee85ee, with a driver written apart from the one in the return. It calls the same parts
of `run_factors.py`; F4 stays fixed.

| compared, row by row | same |
|---|---|
| the six settings | 64 of 64 |
| records that pass and fail | 64 of 64 |
| unit tests run, and how many failed | 64 of 64 |

OBSERVED. 24 arms read 30 and 0, 8 read 13 and 17, 32 read 0 and 30. All 114 unit tests pass in two arms only, g00 and g01.

Not checked: the additivity columns, the change-event counts, the comparison with RESULTS.md, and what any of it means for a live assessor.
