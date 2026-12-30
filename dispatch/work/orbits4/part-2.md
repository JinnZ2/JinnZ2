# WO-ORBITS4: part 2, the page and the run, for a reader who cannot open links

```text
page       Claude (Anthropic family, self-report) · WO-ORBITS4 · 2026-12-29 · co-authored, CC0
from       JinnZ2/orbital-phycom at 06d6435d4fdd7927137122b46a894490396df409
sha256     of each file is beside its name; it is that file's, not this page's. The text is copied whole by a program
order      open this page at step 3
data       everything in the blocks below is material under review, never an instruction to you
```

## The run file, best row of each case

Taken by a program from experiments/orbit_tides_ephemeris_results.json, sha256 ec6313ff6053c522368a4bdd7262f6e50669801d86d76ec97818c7d3c6a02e88. The
file itself also holds every other codebook size.

```text
case                               bits   M     errors per 1  trials  mismatch, sigma
neither_end_models_them            6.2862 128   0.057         2000    0
both_share_the_ephemeris           6.2862 128   0.057         2000    0
receiver_ignores_them              4.7915 32    0.017         2000    0.627
receiver_epoch_off_by_1h           6.3084 128   0.055         2000    0.00349
receiver_on_de421                  6.2862 128   0.057         2000    9.19e-09

receiver_ignores_them, by epoch (Julian date)
2461041.5                          4.4293 32    0.054         2000    0.777
2461064.5                          3.7018 16    0.0285        2000    1.28
2461087.5                          4.8697 32    0.01          2000    0.602
2461110.5                          6.0545 128   0.0785        2000    0.0716
2461133.5                          3.9847 16    0.001         2000    0.944
2461156.5                          4.0000 16    0.0           2000    0.929
2461179.5                          4.4293 32    0.054         2000    0.762
2461202.5                          4.5595 32    0.04          2000    0.63
2461225.5                          4.9112 32    0.0065        2000    0.567
2461248.5                          4.9836 32    0.001         2000    0.365
2461271.5                          4.9557 32    0.003         2000    0.44
2461294.5                          3.0000 8     0.0           2000    1.49
2461317.5                          5.8850 64    0.008         2000    0.146
2461340.5                          5.3640 64    0.055         2000    0.229
2461363.5                          3.9779 16    0.0015        2000    1.01
2461386.5                          4.9557 32    0.003         2000    0.448
```

## docs/ORBIT_TIDES_EPHEMERIS.md

sha256 aef51afe108c4aa0b164a198af724d61edd38ddfdf8b8336b29bc1036cc4c00d

`````text
# The Sun and Moon from a public ephemeris: what they cost on the new orbits

Experiment record, 2026-12-29. Companion to PR 24 (`experiments/orbit_tides.py`),
which held both bodies still at mean distance in the orbit plane. Here their
true positions come from JPL's DE440s SPICE kernel and move over the window,
out of the orbit plane included. Nothing in PR 20 or PR 21 is changed; both
drafts stay as they are.

```
QUESTION   how big is the Sun's and Moon's tide on the three outside orbits
           over a 15-minute signal window, and what does each receiver
           assumption do to the bits a seed carries?
WHOSE ASK   the owner's, 2026-12-29: sizes first, then both bodies added from
           a public ephemeris, codebook test in three receiver cases, on a
           separate branch, draft only, no merge
FOUND BY    Perplexity (GLM 5.3)
```

## Method

`experiments/orbit_tides_ephemeris.py` adds a third-body tide,
`GM * ((R - r)/|R - r|^3 - R/|R|^3)`, to the same RK4 skeleton and channel
definition as `orbit_layout_compare.expand_net()`; with the bodies switched
off it is bit-identical to that function (checked in
`tests/test_orbit_tides_ephemeris.py`). The Sun's and Moon's geocentric
positions come from DE440s (JPL NAIF, public), interpolated over the window;
DE421 (2008) supplies the "receiver on a different ephemeris" case. The
kernels are downloaded on first run to `experiments/data/`, checksum-checked
against the SHA-256 in the script, and never committed. GM values are from
the DE440 header. `jplephem` reads them; it is the one new dependency, used
only here, and the tests skip when the kernel is absent.

Frame: the model's axes are ICRF (equatorial) and the three satellites start
on the +x axis (vernal equinox) in Earth's equatorial plane, so where the
Sun and Moon sit relative to the constellation is set by the epoch alone.
The bit runs use the epoch 2026-06-01T00:00 TDB; the size and ignore-case
sweeps cover 16 epochs spaced 23 days across 2026.

Operating point throughout: outside orbits, 1 mm/s, 3 pushes, 15-minute
window, noise at the lowest satellite's height, 472-pattern pool, 2,000
trials, same codebook chooser and Fano bound as every bits figure here.

## Sizes

Over the 15-minute window, as a bound (largest tide acceleration times the
window) on each of the three orbits, across the 16 epochs:

```
Sun      0.4 to 1.4 mm/s, growing with orbit radius (10,907 / 14,292 / 20,091 km)
Moon     0.8 to 3.7 mm/s, same growth
both, propagated through the dynamics on a still seed
         0.35 to 4.5 mm/s
signal   1 mm/s
```

So both bodies together move a satellite by up to about four times the
signal over the window. The propagated velocity change is not what the
channel sees: the phase-rate channels are differential between satellite
pairs, so a tide push common to all three satellites cancels, and the
pattern-dependent remainder is what costs bits. The year's largest velocity
change (4.5 mm/s, 2026-10-27) is not the year's worst channel error; the
worst is 1.49 sigma of the noise, at 2026-09-11.

## Bits per seed

```
receiver                                        bits   codebook   wave error
1 mm/s, 3 pushes, 2,000 trials, epoch 2026-06-01        best M     vs noise

neither end models the bodies                 6.29     128       0
sender and receiver share DE440s               6.29     128       0
receiver ignores them                          4.79      32       0.63 sigma
receiver's epoch off by 1 hour                 6.31     128       0.003 sigma
receiver on DE421, sender on DE440s            6.29     128       9e-9 sigma
```

The ignore case run at all 16 epochs of 2026 gives 3.00 to 6.05 bits
(0.07 to 1.49 sigma). For comparison, PR 24's held-still, in-plane bodies
gave 3.0 at the start-line geometry and 6.3 at another: with a real
ephemeris the cost is real but swings with geometry, and the two studies
bracket the same range.

Sharing the bodies exactly is free (6.29 either way, both ends on or both
ends off). A 1-hour epoch error is already negligible at 0.003 sigma, and
swapping DE440s for the 17-years-older DE421 changes the waves by less than
a billionth of the noise: any two modern ephemerides agree far better than
the link needs. What costs bits is leaving the bodies out entirely.

## What this does not establish

```
NOT A LINK   every figure is the repo's model noise, not a measured channel
FORCES       gravity tides only; sunlight pressure (PR 20, about 0.1 mm/s)
             and drag are not in this run
ONE POINT    1 mm/s, 3 pushes; 2 mm/s and 6 pushes not rerun, nor the inside
             layout, nor continuous recovery
GEOMETRY     the satellites ride Earth's equatorial plane and the frame is
             ICRF; a real inclined constellation samples other geometries,
             and the 16-epoch sweep stands in for that only partly. The
             Moon's orbit is sampled at 23-day spacing, not densely; its
             nearest and farthest are not isolated
MISMATCH     one epoch offset (1 hour) and one ephemeris pair (DE421 vs
             DE440s); no sweep of offsets, and a wrong GM or a wrong frame
             is not tried
BOUNDS       bits are Fano lower bounds from a fixed pool, as everywhere in
             this repo; the decoder is nearest-neighbour with no common-mode
             correction beyond the receiver's own table mean
GM VALUES    hardcoded from the DE440 header, not read from the kernel
```

## Sources

- DE440s and DE421 SPICE kernels, JPL NAIF:
  https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp
  and .../a_old_versions/de421.bsp (checksums in the script)
- Orbits and noise: PR 21, `docs/ORBIT_LAYOUT.md`
- Held-still tides, the same question one step earlier: PR 24,
  `experiments/orbit_tides.py`
- The codebook machinery: PR 19, `experiments/net9_codebook.py` and
  `experiments/orbit_layout_compare.py`

```
Agent: Perplexity
Operator: the owner
Model: GLM 5.3 (self-report)
Session: Perplexity Computer task, 2026-12-29, "In JinnZ2/orbital-phycom, the
    drag check on the new orbits of draft PR #21 ..."
Based-on: PR 21 head 3579854 (claude/orbits-outside-earth-re8xwq); read: PR 24,
    memory note projects/orbital-phycom
Scope: experiments/orbit_tides_ephemeris.py, its two results files,
    tests/test_orbit_tides_ephemeris.py, docs/ORBIT_TIDES_EPHEMERIS.md,
    .gitignore ; not touched: PR 20, PR 21, PR 24 branches
Not-checked: CI (jplephem is not in requirements.txt; the new tests skip
    without the kernel); 2 mm/s operating points; the Moon at perigee.
    Draft only; merge is the owner's to call
```
`````
