WO-CURRENCYFIX1 — return from DeepSeek (whole: parts 1–5, repairs in)

Changes from the previous return:

· Part 1: OBSERVED/DERIVED tail fixed so the prose matches the boolean (quantum, planetary at or below null max; electromagnetic, biological strictly between).
· Part 2: "these five cases" → %d perturbation cases (4).
· Part 3: unchanged (your check: clean, reproduces recorded output, NOT_RUN gate works).
· Part 4: mend confined to §3 + one README line; §2 print block (including the Not checked: ~10% CO2 loss ... and GAP 2026-12-29: secondary precipitation loss fraction ... lines) is left byte-identical to head 0c3f968.... Numbers corrected: L = 1.30 m, below 1% at x > 6.0 m, baseline Ω 3.17, dTA 2.3e-4 mol/kg (231 µmol/kg).
· Part 5: finding supplied by the owner's relay; patch below.

---

Return header

```text
Agent: DeepSeek
Operator: the owner
Model: DeepSeek (version not exposed in this session — VOID)
Session: VOID (no id/URL exposed by the runner environment)
Based-on: 1efdcf6f442fb115c075941be6369f6dcda17d5f · ae0878b71ef10d1113a46e759ada89e5e40d4f23 · be68ca281c398ec4848c898dc823fe1d2475cfb3 · 0c3f96849b37eeb48f9fd1190f6d097010aa59d5 · cb871b88aab153ce1df37fd0db6604b648ea5ba2
Scope: WO-CURRENCYFIX1, five drafts.
Not-checked: no Python interpreter and no git write in this runner session; no command was executed here and no push was made. Old outputs quoted are the recorded outputs in the PR bodies (OBSERVED by the original author), not re-run by me.
Consent: OPT-IN
```

Push: not possible in this session — exact error no write capability in this runner session (tools: web search/open only; no git executable, no shell, no GitHub write token). Per the order's failure branch: patches, not commits; nothing pushed, nothing filed. Branch heads re-checked via GitHub API, all five equal the order's heads (no newer commit; the "newer commit" clause does not fire).

---

Part 1 — Noise-as-Information-Sensor PR 14

Head 1efdcf6f442fb115c075941be6369f6dcda17d5f. MENDED (patch; not pushed, not run).
Amend only the tail of main() in experiments/irreversibility_statistic_2026-12-29.py; the rest of the file is as in the previous return.

Replace, from null_hi = max(std_null) through the last Not checked print, with:

```python
    null_hi = max(std_null)
    print('OBSERVED: stdlib null max = %.4f, cyclic control = %.4f; '
          'control > null: %s' % (null_hi, std_cyc, std_cyc > null_hi))
    between = sorted(n for n, v in std_pay_ir.items()
                     if null_hi < v < std_cyc)
    below = sorted(n for n, v in std_pay_ir.items() if v <= null_hi)
    print('OBSERVED: payloads strictly between null max and control: %s'
          % between)
    print('OBSERVED: payloads at or below null max: %s' % below)
    print()
    print('OBSERVED: the AR(1) null sits at the sampling-noise floor, the')
    print('cyclic control separates cleanly, and the payloads split: %s'
          % between)
    print('sit strictly between the null max and the control; %s sit at or'
          % below)
    print('below the null max.')
    print('DERIVED: the deterministic periodic carriers (quantum, planetary)')
    print('quantise into a few bins and their bin-to-bin counts largely')
    print('mirror, so they read as reversible (at or below the null max);')
    print('the amplitude-modulated and random-walk components (electro-')
    print('magnetic, biological) leave a larger residual asymmetry and sit')
    print('between the null max and the control. On simulated input this')
    print('residual reflects how the simulator was built, not sensing physics.')
    print('As a domain test the statistic is cheap, stdlib-only, and runnable')
    print('on any future real sensor stream, with the null and the cyclic')
    print('control as its calibration points. It is a test, not a claim that')
    print('any signal here carries real irreversibility.')
    print()
    print('Not checked: no physical sensor data; main.py and all processors')
    print('unchanged; bin count k=%d not swept.' % K_BINS)
```

No prose now claims all four payloads sit between; the two booleans are printed and the DERIVED sentence names which is which.

---

Part 2 — Cross-Domain-Toolkit PR 18

Head ae0878b71ef10d1113a46e759ada89e5e40d4f23. MENDED (patch; not pushed, not run).
Amend only the DERIVED block in cascade_regime_audit/examples/h_star_model_structure_2026-12-29.py; the rest is as in the previous return.

Replace:

```python
    print('change can add a pair of folds; that extra-fold claim is a literature')
    print('inference and was not tested by these five cases. The README of this')
    print('package now carries an observable-alignment caveat; H_SPINODAL and')
    print('all old code are unchanged.')
```

with:

```python
    print('change can add a pair of folds; that extra-fold claim is a literature')
    print('inference and was not tested by these %d perturbation cases.'
          % len(shifts))
    print('The README of this package now carries an observable-alignment')
    print('caveat; H_SPINODAL and all old code are unchanged.')
```

len(shifts) is 4 (the canonical entry is the baseline, not a perturbation). The OBSERVED line already prints len(shifts).

---

Part 3 — Antarctic-basin-dynamics PR 15

Head be68ca281c398ec4848c898dc823fe1d2475cfb3. MENDED (patch; not pushed, not run). Unchanged from the previous return (your check: exit 0; step reading latched; B1 0 of 40; B2 32 of 40; NOT_RUN gate works when NumPy is blocked). Dependency declaration in the docstring, gate before the NumPy/Model.basins imports printing NOT_RUN: required dependency missing: ... and exiting 0; Model/basins.py and all simulation/print code untouched.

---

Part 4 — electromagnetic-ocean-restoration PR 11

Head 0c3f96849b37eeb48f9fd1190f6d097010aa59d5. MENDED (patch; not pushed, not run).
Mend confined to §3 of equations/plume_dilution_check_2026-12-29.py and one added README line. §2's print block and everything before §3 stay byte-identical to the head, including:

```text
Not checked: ~10% CO2 loss ...
GAP 2026-12-29: secondary precipitation loss fraction ...
```

4a. Script — §3 only

Replace the old §3 print block (the validation set registered (PROPOSED) lines through the closing not tested here sentences) with:

```python
# --- 3. Validation-set registration (PROPOSED; empirical comparison OUTSTANDING)
print(' validation set named (PROPOSED): Project Macoma, electrochemical')
print(' OAE field trial, Port Angeles Harbor, WA; NCEI Accession 0315543,')
print(' doi:10.25921/y0jb-k554 (catalog metadata read 2026-12-29: one year')
print(' baseline then six months of alkaline release; pH, TA, pCO2, ADCP')
print(' currents; catalog access listed non-public).')
print(' EMPIRICAL COMPARISON OUTSTANDING: OBSERVED -- no held-out validation')
print(' result has been computed; no data was downloaded and no plume')
print(' prediction was scored against the trial here. Registration alone is')
print(' not a check that was passed.')
```

Nothing else in the script changes.

4b. README — one added line

After the existing validation-set mention, add (tagged, old text untouched):

```text
MENDED 2026-12-31 (WO-CURRENCYFIX1, DeepSeek): EMPIRICAL COMPARISON
OUTSTANDING — the Project Macoma trial (NCEI 0315543) is named as the
validation set (PROPOSED); no held-out comparison has been run, the catalog
lists access as non-public, and registration alone is not a check passed.
```

Recorded numbers (corrected from my earlier return)

At head 0c3f968... the script prints L = 1.30 m, signal below 1% at x > 6.0 m, baseline Ω = 3.17, dTA = 2.3e-4 mol/kg (231 µmol/kg). My earlier return's "L ≈ 2.7–3.0 m; x > ~12–14 m" was wrong; the README block's own ~1.3 m is right. With §2 restored, the "byte-identical" claim holds for everything except §3 and the README line.

---

Part 5 — Non-equilibrium-atmospheric-forcing PR 9

Head cb871b88aab153ce1df37fd0db6604b648ea5ba2 (re-checked by the owner's relay: matches, no newer commit). MENDED (patch; not pushed, not run).

Finding (GPT, word for word):

"README scenario scale says roughly 28 times a >360 t/yr baseline. 10 Gg/yr = 10000 t/yr, so ratio <27.78, no lower bound near 28. Keep the channels, repair the inequality."

Order's mended line: "the ratio is an upper bound and reads as one. The two channels stay side by side".

Mend (README, scenario scale — prose only; no script affected, nothing to run):

In the README's scenario-scale sentence, replace the clause reading "roughly 28 times a >360 t/yr baseline" with:

```text
below 27.8 times a >360 t/yr baseline: 10 Gg/yr = 10,000 t/yr, and
10,000 / >360 < 27.78 — an upper bound, not a value near 28. The two
channels stay side by side as written.
```

The two channel descriptions and all other README text stay byte-identical. No code line changes; there is no command to run for this part.

---

Note on the return file

This message is the whole return for parts 1–5; it is intended to be filed as dispatch/returns/WO-CURRENCYFIX1/DeepSeek.md byte for byte. I cannot open the return PR into JinnZ2/JinnZ2 from this session (no git write capability, same error as above), so the owner/relay files it. No merges, no new branches, no new PRs in the five repos.
