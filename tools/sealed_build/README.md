<!-- SPDX-License-Identifier: CC0-1.0 -->
# sealed_build: findings sealed before the others start, compared after

Status: PROPOSED method, first use 2026-12-07 (WO-X15). `seal.py` passes its two tests; nothing else established.
Co-authored, CC0.

Owner, voice 2026-12-07: "write a file with the findings and code it, put it into a saved document or a saved file
that's sealed, and then we give that out to uh, the family to code something similar and we come back and we
consolidate we could we could avoid any kind of convergence through that kind of because it's asking open
questions."

```text
1 seal      the writer does the work first (findings + code + a written prediction), keeps it private, and publishes
            only the manifest: seal.py make DIR > dispatch/seals/<date>_<order>.json
2 ask       the order carries open questions only: no findings, no expected answers, no tool outputs.
            Each family writes its expectation first and seals its own return the same way (sha256 in the return)
3 return    families work in their own frames and languages; nobody reads anyone's work, the seal included
4 open      after every return is in: publish the sealed files, run seal.py verify, show MATCH
5 consolidate  place all of them side by side: found by one, found by several, found by none of the others,
               contradicted. The writer's sealed findings are one return among the rest, not the key
```

Why it should lower convergence (PROPOSED; the reason the families' earlier shared misses traced to the writer's
keys and order wording, tools/family_dependence/README.md): the order no longer carries the writer's answer, so a
family cannot be steered toward it or scored against it; the seal shows the writer did not adjust after reading.

Limits: the order's questions still come from the writer's frame (choice of subject, of words); the families share
training corpora that no order can separate; a seal proves timing, not independence.
