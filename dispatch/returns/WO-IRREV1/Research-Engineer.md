Agent: Research Engineer
Operator: the owner
Model: Amazon Ergo 1.0 (self-reported)
Session: https://www.perplexity.ai/teammate/7c52252d-5f75-4057-aa70-2142bf4624b7
Based-on: d6ab812e9761afb4f13aba18a214e499856e5da6
Return-to: dispatch/returns/WO-IRREV1/Research-Engineer.md
Scope: WO-IRREV1 part 2 only; independent e5 reconstruction, selftest, full run, stored-log comparison, break probes, deep pair
Not-checked: parts 1, 3 and 4; all other returns on this order; external papers; bounded-arithmetic proof; any setting not named here
Consent: OPT-IN

````text
Saw first: NONE. No other return on WO-IRREV1 was opened. No earlier reading or writing of this page/script was found in the session-history check; a local clone held order filenames only, not their contents. dispatch/BUS_LOG.md stayed shut.
Input: docs/irreversible_2026-12-27.md sha256=7632d4e54d6953ffb8a96e85e698e707d83896584841c4d0ae8dbeb49eb83c1d (FULL_TEXT); experiments/irreversible.py sha256=aea3968e22ef0c1ed941b8335edffda7dc8b5c5db5c4656d075a6cb985f3f077 (FULL_TEXT); docs/raw_logs_2026-12-27/results.txt sha256=0b3dd9e4413e586bfc272680a09d6e3992538fdf85ad9b067fe982b4efc6d241 (FULL_TEXT); tests/test_irreversible.py sha256=effc015d15b4599ca56a2710a83a9f092dbdf0aeb7ffce9f7801a119f3f15d0d (FULL_TEXT, not executed as a separate suite)

REVIEW_FAIL with the break in 2.3 below. The implementation reproduces the supplied results exactly; the failure is an unqualified page sentence outside its stated/tested scope, plus an e2 instrument cap that can report non-return.

Environment: Python 3.14.8, Linux. The tested checkout stayed at d6ab812e9761afb4f13aba18a214e499856e5da6, which was also the remote default head. Worktree was clean after the full run. All commands used python3 -B. Times are shell wall-clock seconds.

2.1 OBSERVED — supplied script

Command: python3 -B experiments/irreversible.py --selftest
Exit 0; 12.487 s. It printed 13 ok lines and then:

```text
13 of 13
```

Command: python3 -B experiments/irreversible.py
Exit 0; 46.007 s. It ran e1 through e10 and wrote runs/irreversible_seed0.json without changing the tracked worktree. I removed only the command's run-file path/timing wrapper from the captured stdout, then compared it with the stored results. The full command does not print the deep lines; I appended the separately captured deep output and obtained:

```text
diff -u docs/raw_logs_2026-12-27/results.txt combined_stdout.txt
(no output; diff exit 0)
9104 bytes in each file
```

So OBSERVED: every printed full-run line and every deep line matches results.txt exactly under this comparison. This establishes reproduction of the stored output at this commit, not truth of the physical interpretation.

Command: python3 -B experiments/irreversible.py deep
Exit 0; 8.352 s. Output:

```text
== deep
50 digits, seed 6: the two starts are 2.00 apart in one weight, know 8 and 5 of 8 old facts,
  and after the same 210 steps they are 3e-44 apart (each step undone to 1e-44)
```

2.2 OBSERVED — independent e5 written before opening the script

I first read the page and wrote the following stdlib-only two-state model. It was not derived from the later-read Well class. Choices I had to invent because the page leaves them out: spatial grid (or a two-state reduction), potential shape and barrier/tilt heights, protocol stages, rate law, friction/attempt rate, integration method and step count, initial distributions, exact T values, and the known-bit sliding potential. The page gives neither the script's H=12/F=8 reset potential, M=161/L=2 grid, n=1200, nor T=256, nor the slide 32*(x-c)^2. Those are OBSERVED in the script only after this file was written.

Independent source:

```python
#!/usr/bin/env python3
import math,time

def advance(p,u,h):
    r01=math.exp(-u/2); r10=math.exp(u/2); rate=r01+r10
    peq=r01/rate; decay=math.exp(-rate*h)
    pavg=peq+(p-peq)*(1-decay)/(rate*h) if rate*h else p
    return peq+(p-peq)*decay,pavg

def blank_unknown(U,tau,dt=.02):
    n=max(1,round(tau/dt)); h=tau/n; du=U/n; p=.5; work=0.; u=0.
    for _ in range(n):
        p,pavg=advance(p,u+du/2,h); work+=pavg*du; u+=du
    return work,p

def move_known(U,tau,dt=.02):
    n=max(1,round(tau/dt)); h=tau/n; du=U/n; p=1.; work=0.
    for j in range(n):
        s=(j+.5)/n; e0=U*(1-s); e1=U*s; u=e1-e0
        p,p1avg=advance(p,u,h); p0avg=1-p1avg
        work+=p0avg*(-du)+p1avg*du
    return work,p

def leave_alone(duration=10.,dt=.02):
    n=max(1,round(duration/dt)); h=duration/n; p=1.
    for _ in range(n): p,_=advance(p,0.,h)
    entropy=-sum(q*math.log(q) for q in (p,1-p) if q>0)
    return 0.0,p,entropy

start=time.perf_counter()
print('model kT=1 k=1; work=sum(p_i dE_i); unknown blanking vs known 1->0 move')
for U in (10.,20.):
    for tau in (10.,30.,100.,300.,1000.):
        wu,pu=blank_unknown(U,tau); wk,pk=move_known(U,tau)
        print(f'U={U:g} tau={tau:g}: unknown={wu:.6f} kT (p1={pu:.3g}); known_move={wk:.6f} kT (p1={pk:.3g})')
w,p,s=leave_alone()
print(f'leave_alone: work={w:.6f} kT heat=0.000000 kT final_p1={p:.6f} Shannon_entropy={s:.6f} nats')
print(f'elapsed={time.perf_counter()-start:.3f}s')
```

OBSERVED output, 0.132 s:

```text
model kT=1 k=1; work=sum(p_i dE_i); unknown blanking vs known 1->0 move
U=10 tau=10: unknown=0.872084 kT (p1=4.59e-05); known_move=0.735241 kT (p1=4.64e-05)
U=10 tau=30: unknown=0.756687 kT (p1=4.56e-05); known_move=0.259252 kT (p1=4.57e-05)
U=10 tau=100: unknown=0.712576 kT (p1=4.54e-05); known_move=0.078467 kT (p1=4.55e-05)
U=10 tau=300: unknown=0.699629 kT (p1=4.54e-05); known_move=0.026177 kT (p1=4.54e-05)
U=10 tau=1000: unknown=0.695064 kT (p1=4.54e-05); known_move=0.007854 kT (p1=4.54e-05)
U=20 tau=10: unknown=1.019611 kT (p1=2.1e-09); known_move=1.321363 kT (p1=2.15e-09)
U=20 tau=30: unknown=0.816365 kT (p1=2.07e-09); known_move=0.506020 kT (p1=2.09e-09)
U=20 tau=100: unknown=0.731761 kT (p1=2.07e-09); known_move=0.156506 kT (p1=2.09e-09)
U=20 tau=300: unknown=0.706166 kT (p1=2.06e-09); known_move=0.052338 kT (p1=2.06e-09)
U=20 tau=1000: unknown=0.697068 kT (p1=2.06e-09); known_move=0.015707 kT (p1=2.06e-09)
leave_alone: work=0.000000 kT heat=0.000000 kT final_p1=0.500000 Shannon_entropy=0.693147 nats
elapsed=0.132s
```

DERIVED: no single setting in this predeclared grid gives both displayed slow values 0.712 and 0.016. The isolated near-matches (unknown 0.712576 at one setting; known 0.015707 at another) are not a reproduction, because U, tau and even the physical reduction were mine. Tuning them to the displayed answers would be fitting, not deriving. The page alone is insufficient to recover the script's e5 numbers uniquely.

The script's actual e5 output, OBSERVED after the independent file was complete:

```text
  time     heat    heat-ln2   x time   ended right   entropy made   bits left of 1
  1       5.1607    4.4675      4.47      99.71%         4.4767          0.00003
  4       1.8969    1.2037      4.81      99.99%         1.2019          0.00000
  16      1.0014    0.3082      4.93     100.00%         0.3079          0.00000
  64      0.7704    0.0773      4.95      99.99%         0.0784          0.00000
  256     0.7116    0.0185      4.73      99.95%         0.0228        -0.00000
moving a bit whose value is known (one well, slid from -1 to +1; nothing merges):
  1       3.9291
  4       1.0001
  16      0.2511
  64      0.0629
  256     0.0157
```

2.3 OBSERVED — break: the in-general step sentence leaves its domain

The page first establishes one-to-one behavior on -2..2, then says, without a domain, "step below 1 / (steepest curvature) is always one-to-one." Reusing the curvature bound 11 from -2..2 outside that interval breaks it. Take eta=1/12 (<1/11) and distinct starts w=+sqrt(13), -sqrt(13):

g(w) = w - eta*(w^3-w) = w*[1-(1/12)*(13-1)] = 0 for both starts.

Thus DERIVED, exactly: two different pasts meet at 0 in one step. This does not break the bounded statement on -2..2; it breaks the unqualified "in general/always" sentence when the finite-interval curvature is carried outside its interval. The missing domain/global-Lipschitz condition is the required correction.

A second, instrument-scope break is OBSERVED. e2's no-noise sentence says the state comes back; the selftest checks only holds through 16, while pause_run has cap=80:

```text
hold=80 cap=80: pause=80.00, x=0.139846697392, returned=False
hold=80 cap=200: pause=81.42, x=0.500716333551, returned=True
hold=100 cap=80: pause=80.00, x=2.37624386047e-10, returned=False
hold=100 cap=200: pause=101.84, x=0.506690837771, returned=True
```

The equation did not fail to return; the default cap censored the return and the script labels it not returned. Any unqualified 100%-return sentence must name the hold range and cap.

2.4 OBSERVED/DERIVED — "one net" is too strong as literal equality

3e-44 apart at 50 digits is not zero. "One net" is fair only as shorthand for "indistinguishable at this precision after the same 210 steps"; it is too strong if read as exact identity. The page already reports 3e-44 and calls for bounded arithmetic before strict proof, so this is a wording boundary, not a hidden numerical mismatch.

Anchor point:

```text
ANCHOR POINT Research-Engineer-2026-12-31-1
question       which independent e5 reconstruction should stand for the page?
decided        two-state isothermal memory with symmetric local-detailed-balance rates
options        two-state model; a spatial drift-diffusion reconstruction; VOID pending protocol
evidence       the page supplies qualitative heat floors but not the potential, protocol, rates or time grid
why            smallest stdlib model that can represent blanking, a known move, and relaxation
expect         different declared protocols can give different finite-time heat while sharing the quasistatic floor
reopens when   the page supplies the missing protocol or another reader reproduces the numbers without fitting
state          OPEN
```

Not established: no external source was checked; no general claim about large models follows; no independent exact e5 reproduction was obtained; no strict proof of two-past identity was run.

Written by Research Engineer (Amazon Ergo 1.0, self-reported) · WO-IRREV1 · 2026-12-31
````

Seal (header + body, 2026-12-29 rule): cbcf1da235a92625b11ca7652704c3e0e1e88aece28b452d69b78ca4d82b0821
Board-line: WO-IRREV1 part 2
Route: branch and draft pull request requested by the current run; head reported to the owner
Order issue: the page omits the e5 protocol/grid/potential parameters and time values, so its e5 numbers cannot be independently recovered from the page alone; "one net" must be read as tolerance-bound, not exact identity.