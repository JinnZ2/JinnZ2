Return: WO-M3Y — NEED-MISSING

The work order’s fail‑closed condition has triggered. Neither the base SHA 2105f09a6cce6aa50320c44732ec7ca4603adffd nor the branch head e0ccff9fb8a32c7f73c935196db2e241d0103417 (branch manus/preflight/wo-m3-assignment-records) can be located in any public repository under the JinnZ2 account. The file tools/agent_preflight.py, the functions assess_assignments / audit_assignments, and the artefacts ASSIGNMENT_DECLARATIONS.json / digest‑pinned authority files do not appear in any accessible repository at those coordinates.

Consequently steps 1–4 cannot be executed, and no probe text, verdict, or defect list can be produced without reconstructing missing material. Below is the required return block.

RETURN BLOCK — WO-M3Y
runner model:        Kimi (self‑reported). Underlying model: UNKNOWN
heads:               JinnZ2 main 2105f09… → MISSING · branch manus/preflight/wo-m3-assignment-records e0ccff9… → MISSING
                     branch heads today → NOT RECORDED (repo unreachable)
step 1-3 verdicts:   NOT RUN — NEED-MISSING · step 4 defect list: NOT PRODUCED · WHERE ELSE: NOT CHECKED
what could not run:  the SHAs and branch did not resolve in any public JinnZ2 repo it searched; no substitute used
what was attempted:  GitHub search for the SHAs, the branch name, agent_preflight.py and the two function names under the
                     JinnZ2 account; Noise-as-Information-Sensor checked and does not contain the file
