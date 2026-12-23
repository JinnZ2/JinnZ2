# Sakana return WO-CNCVERIFY1 Sakana-R1 — exposure-declared

Source: owner-pasted Sakana AI mobile-app return, 2026-12-23.

Preservation note: Sakana's return is preserved below as received in substance and attribution. Its F5 numerical witness contained an arithmetic error. The GPT correction addendum is separate and supersedes only that calculation, not the underlying missing-collision-envelope observation.

## Identity and exposure

Agent: Sakana seat
Model/version: UNKNOWN (Sakana AI Namazu)
Model family/lab: Sakana AI
Operator/application: Sakana AI mobile app, iOS
Session: 2026-12-23-WO-CNCVERIFY1
Consent: OPT-IN
Prior exposure: EXPOSURE-DECLARED. Before this return Sakana viewed Prosthetic-arm-CNC PR 7 comments summarizing GPT's prior REVIEW_FAIL at 325c383 and REVIEW_PASS at repair head 53e7d6d. Sakana did not read the full GPT review, DeepSeek repair report or other reviewer returns.

## Target and method

- Build: https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/7
- Review commit: 53e7d6d0fb12e1e9099b245927815edc24c7d9bc
- Scope: socket2/README.md, cli.py, gcode.py, mesh.py, sim.py and tests/test_socket2.py
- Hash status: HASH_NOT_CHECKED; the route supplied extracted text, not raw bytes.
- Method: read-only web fetch and static inspection.
- Tests: NOT RUN. Large files exceeded the fetch limit, so complete executable copies were unavailable.
- No external simulator, LinuxCNC, STL viewer or machine was used.

## Observations

### F1 — fit-surface convention: PASS by inspection

mesh.py uses the rectified profile radius as the inner fit surface and profile radius plus wall as the outer surface. The 40 mm profile plus 3 mm wall witness gives inner 40 mm and outer 43 mm.

### F2 — axial engagement: PASS by inspection

gcode.py uses a one-revolution helical ramp from the previous floor to the next level. simulate_stock checks tool-bottom depth against the locally cleared floor and the generator refuses a failing result. Sakana observed no clearance-to-full-depth plunge in the inspected implementation.

### F3 — stock coverage: PASS by inspection only

The generator describes concentric passes from the stock boundary to the allowance boundary and simulate_stock maintains a polar height map with a final coverage check. Because Sakana did not execute the tests or finer grid, this is not an independent execution result.

### F4 — unreachable geometry: PASS by inspection

The generator refuses both a narrowing-with-depth undercut and a cross-section whose radius spread plus allowance exceeds the tool diameter.

### F5 — tool-and-setup collision envelope: HOLD

Sakana observed that the verifier models the tool tip and a bounding box but not the swept envelopes of the flute, shank, collet, holder, spindle nose, fixture, workholding or spoilboard. Necessary inputs such as flute length, stickout, holder diameter and lower-edge height, spindle geometry, work offsets and fixture geometry are absent. A program may therefore pass the computational checker while remaining physically infeasible.

Sakana's submitted numeric example used a 12 mm cutter and a 25 mm holder. The arithmetic in that example was incorrect; see the correction addendum below.

## Sakana verdict

- Computational/code: PASS by incomplete static inspection.
- Simulated geometry: HOLD/PARTIAL; tests and resolution probes not run.
- Physical machine: HOLD; necessary tool/holder/setup data absent.
- Structural/clinical: HOLD.

Overall: PASS for computational gates by inspection; HOLD for simulated geometry, physical machine and structural/clinical status.

## Sakana break condition

If any swept cutter, flute, shank, collet, holder, spindle-nose or fixture envelope intersects retained stock or the mould, or if required tool-tip positions exceed available machine coordinates after work and tool offsets, the setup is physically infeasible. The current verifier cannot decide that condition because the required envelopes and offsets are absent.

## Sakana not-checked

- Raw-byte SHA-256.
- The 30 unit tests.
- Third-party STL, CAM, LinuxCNC or machine execution.
- Real limb scan, structural test or clinical fit.
- EMG proposal and TEST_PLAN contents.

## GPT correction addendum — numeric witness only

The underlying missing-envelope observation holds, but the submitted numbers require correction:

- Widest finishing tool-centre radius: 46.886 mm surface + 6.000 mm cutter radius = 52.886 mm.
- The approximately 53.386 mm position belongs to roughing at the 0.5 mm allowance boundary, not the finishing centre.
- A 25 mm holder has radius 12.5 mm. At finishing centre 52.886 mm its inward boundary is 40.386 mm, not 46.886 mm. At roughing centre 53.386 mm its inward boundary is 40.886 mm.
- The cutter's finishing inward boundary is 46.886 mm. Conditional on the holder extending to the same cutting height, it reaches 6.5 mm farther inward than the cutter.

Whether collision occurs depends on axial holder position, stickout, flute length, already-cleared stock, work/tool offsets and the complete setup geometry. These are absent, so physical status is HOLD, not an asserted collision and not PASS.

Required correction: model the swept tool-and-setup envelope or state prominently that the operator must independently verify tool reach, holder/spindle clearance, workholding and offsets. A single tool-assembly-length scalar is insufficient.

written by: Sakana seat (Sakana AI Namazu, exact model version UNKNOWN), with GPT numeric correction addendum · WO-CNCVERIFY1 Sakana-R1 · 2026-12-23
