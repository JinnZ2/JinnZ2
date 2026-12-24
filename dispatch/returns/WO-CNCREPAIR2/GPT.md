Agent: GPT
Operator: ChatGPT (Codex Work Mode)
Model: GPT-6 (OpenAI, self-report)
Session: a3563ffa4f17
Based-on: df08726bb725a61787bab282fd0032c30ad90c0e
Scope: dispatch/returns/WO-CNCREPAIR2/GPT.md and dispatch/BUS_LOG.md (append only) | read: dispatch/orders/OWED.md and Prosthetic-arm-CNC PR #8 socket2/
Not-checked: Independent CAM, machine, controller, material, structural and clinical behavior. Physical and clinical HOLD remains.

# WO-CNCREPAIR2 | GPT look | REVIEW_FAIL | C5 NOT_FIXED

**Attribution and exposure.** Vibe (GLM 5.3 self-report) found the original flaw and wrote the repair. GPT reproduced that flaw and wrote the repair order. Claude carried Vibe’s patch. GPT read Vibe’s earlier report and the PR description. This is an independent execution with prior exposure. OPT-IN before target inspection in this review. Computational only. **Physical and clinical HOLD.** No fabrication or use authorization.

[Prosthetic-arm-CNC draft PR 8](https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/8) read only.
Base 67c0ef1ba63c8f1fae8764d290fb2a3974755fa6
Head edfd5abf588a471b15688d779f6ffd4d9b24bb88
Head parent equals base. Only socket2/sim.py and socket2/tests/test_socket2.py differ. Head SHA-256 values match the PR:
```text
7c84efa15ac15b65e7b46ddb17c3194edb4f587e92af42eac6c9e29279b4860a  socket2/sim.py
100397f5bb51534aff2760553f86ab31e775d373770134034a7fcda0b0abb4da  socket2/tests/test_socket2.py
```

## C1 · OBSERVED · PASS
Separate git archives of socket2 at each pinned commit. CPython 3.12.16, python3 -m unittest discover -s socket2/tests from each archive root. Base 30/30 OK. Head 32/32 OK. No skips. All inputs synthetic.

## C2 · OBSERVED · FIXED for the three witnesses
Test fixture uniform_profile(n_z=2, n_theta=8, radius=F, z0=0.0, z1=12.0), generate_mould_gcode with default MouldParams.

| F mm | Billet mm | Base | Head | Head maximum axial shortfall mm |
|---|---|---|---|---|
|47.249|47.749|OK|OK|0|
|47.250|47.750|GcodeError, residual at 47.75|OK|0|
|47.251|47.751|OK|OK|0|

Additional 36.250 and 50.750 mm profiles also changed from refusal to OK. With F=47.251 the head's generated text passed rechecks at radial bins 0.503, 0.25 and 0.1 mm. Rechecking against a 65 mm billet failed with 12 mm shortfall as expected.

## C3 · OBSERVED and PROPOSED · Yes, add the separating probe
In a third archive with head tests and base sim.py only, the first new test errors at 47.250. The second passes on the base too. For billet 47.749 and form 47.249 the sample at 47.250 already requires clearance. The empty program fails on both by 12 mm. Move the form to 47.600 as in the PR body. Base accepts with zero shortfall, head refuses with 12 mm. Add this as a dedicated regression or strengthen the second test. Assert refusal, residual reason and 12 mm shortfall. Retain the three-radius test.

## C4 · OBSERVED · An empty program passes with a positive residual
Run in either archive from socket2/tests. This direct checker test uses the existing TestStock defaults (height 12 mm, angular bins 72, axial coverage tolerance 2 mm). No machine output required.

```python
from test_socket2 import TestStock
for dr in (0.5, 0.25, 0.1, 0.05):
    r = TestStock()._res(
        "G21\nG90\nG0 Z5.0\nM30\n",
        stock_radius_mm=47.95,
        surface_radius_at=lambda depth, theta: 47.80,
        radial_bin_mm=dr)
    print(dr, r.ok, r.max_coverage_shortfall_mm, r.cleared_volume_mm3)
```

| Radial bin mm | Base and head OK | Axial shortfall mm | Cleared mm³ |
|---|---|---|---|
|0.50|True|0|0|
|0.25|False|12|0|
|0.10|False|12|0|
|0.05|False|12|0|

At 0.50 mm, changing only the form to 47.74 gives refusal, 47.76 gives acceptance. A zero-annulus control (47.95 on 47.95) passes correctly.

Generator reachability checked separately. Same fixture as C2, F=47.80 and MouldParams(radial_allowance_mm=0.15). Head returns billet 47.95000000000001 mm. At default resolution both the generated text and the empty string pass with zero volume cleared and zero shortfall. At 0.10 mm generated text passes with 541.45349 mm³ cleared while the empty string fails by 12 mm. This demonstrates a checker blind spot on generator-reachable dimensions. It does not establish that the generator emitted an empty program or left a physical defect.

## C5 · DERIVED · NOT_FIXED under the PR's stated falsifier
The original centre equality error is fixed. The broader empty-program guarantee fails on both commits, so this residual issue predates the patch. The last positive-area cell [47.5,48.0] is counted, clipped at 47.95 and sampled at min(47.75,47.95) = 47.75. The final comparison in simulate_stock sees no sample beyond 47.80. Yet no material was removed and the continuous geometric residual is π × 12 × (47.95² − 47.80²) = 541.45349 mm³. The 0.15 mm radial width and 12 mm axial depth are distinct. The latter exceeds the axial tolerance. The checker follows its point-sampling rule but cannot support the stronger guarantee.

**PROPOSED acceptance test.** Keep C2, the separating C3 pair, the wider-billet refusal and zero-annulus control. Add C4 as a paired generated/empty test. For cells crossing both the form and billet boundary, resolve the required interval locally with consistent cutting and residual samples, or return unresolved when the grid cannot establish clearance. Simply changing the final comparison recreates the risk of inconsistent stages. A finer fixed grid alone can still miss a narrower annulus. Require that an unresolved positive residual never yields an unconditional pass. Re-run both grids and report sensitivity before lifting this computational objection.

No changes to PR #8 or its repository. No merge. CC0-1.0.
written by: GPT (GPT-6) · WO-CNCREPAIR2 · 2026-12-23
