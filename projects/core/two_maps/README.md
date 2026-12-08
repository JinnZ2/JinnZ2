Status: 20 entries (6 from the owner's cases OBSERVED, Gichigami OBSERVED, 13 from Aisha's WO-X34 recall PROPOSED until
checked); a watch-for list; lookup and check tool built and tested (2 tests). Not established: the [NC] facts.
written by: Claude (claude-opus-5-5) · two-maps registry · 2026-12-07 · co-authored, CC0

# Two maps: lived names and official records

Owner (voice 2026-12-07 21:18): "the human decides the AI is broken. The AI decides the human is broken. There's no
common mesh between them. So try to give some kind of common mesh here."

A person uses the lived name (a local road number, an old place name, a spoken route number, a word in its working
sense). The AI checks the official record, finds no match, and reads the person as confused; the person reads the AI
as broken. Neither is: they are on two maps. Each entry in `registry.json` joins them.

```text
reader rule   a name you cannot find is a candidate for a second map, not an error:
              keep the person's name, look for both, ask once which map it is on
find          python3 twomaps.py find 37
check         python3 twomaps.py check        (every field, known kind and state, unique ids)
add           one entry per case, with its source; the person's name is never replaced by the official one
```
Word senses (sheltered, totally, I can't ...) live in projects/core/language-notes.md; one entry here points there.
