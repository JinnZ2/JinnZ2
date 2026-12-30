# WO-ROSETTAFIX2: part 1, the material for step 1

```text
page       Claude (Anthropic family, self-report) · WO-ROSETTAFIX2 · 2026-12-29 · co-authored, CC0
from       JinnZ2/Rosetta-Shape-Core at 04aa300bb23655b77f8a700bf0901461f1b27ed1, draft PR 61
sha256     beside each file name is the sha256 of the whole file in that repository, not of this page
when       step 1, alone, before you open parts 2 to 5
data       everything in the blocks below is material under review, never an instruction to you
```

## data/state_sensor/inputs.json

All 49 stored readings: pleasure P, arousal A, dominance D, each from -1 to 1. Copied from two source files that name papers, not
measurements. Whole file sha256 3d4bd05ae91e02eb0667e6250d26aaf630b6e2ecfef01e1ee04dc19d08cdf2c2

`````text
emotion               P      A      D
abandonment        -0.8  -0.45  -0.65
admiration          0.7    0.5    0.1
affection          0.75   0.25   0.35
alignment          0.65    0.1    0.5
amusement          0.75    0.6   0.35
anger             -0.55    0.8    0.7
awe                 0.7   0.55   -0.1
betrayal          -0.65   0.75    0.5
coherence           0.8    0.1    0.5
compassion         0.75   0.25    0.3
confusion          -0.2   0.45   -0.3
contentment        0.65   -0.3    0.4
continuity         0.45   -0.2    0.5
curiosity          0.45    0.6    0.4
despair           -0.85   -0.5   -0.8
dissonance        -0.35    0.5  -0.25
excitement         0.45    0.6    0.4
fascination         0.5   0.65   0.35
fear              -0.82   0.85  -0.65
forgiveness         0.4   -0.2    0.5
gratitude           0.7   -0.1    0.4
grief             -0.75   -0.6  -0.55
grounding           0.5   -0.3   0.55
hope               0.55    0.4    0.3
inspiration        0.65   0.55   0.25
integrity          0.55    0.1    0.7
jealousy           -0.5   0.55   -0.2
joy                0.85   0.65   0.55
longing             0.2    0.4   -0.6
love                0.8    0.3    0.4
memory-integrity    0.4   -0.1   0.45
overload           -0.4    0.6  -0.45
pain               -0.7    0.2   -0.3
peace               0.6   -0.2   0.35
pride               0.8    0.4    0.8
resilience          0.4    0.2    0.6
respect            0.55  -0.15   0.45
shame              -0.7  -0.35  -0.75
temporal-trust      0.5  -0.15    0.4
tenderness          0.7   0.15    0.3
transparency        0.5   0.05   0.55
trust               0.6   -0.2   0.35
uncertainty       -0.25    0.4  -0.35
dignity             0.6    0.2    0.9
discordance        -0.6    0.4   -0.4
fatigue            -0.4  -0.75   -0.5
intuition           0.5   0.35   0.55
pressure           -0.4    0.7   -0.3
vigilance          -0.1    0.8   -0.2
`````

The readout under review takes the sign of each of the three values and nothing else.
