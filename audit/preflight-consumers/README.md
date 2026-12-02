# WO-M2a — agent_preflight consumers

PROPOSED: This draft claims `audit/preflight-consumers/` for a read-only consumer inventory requested by WO-M2a at dispatch commit `681726b`.

OBSERVED: The work order requires repository, path, line, exit-code/stdout consumption, and the exact commit read for every caller. No implementation or exit-code contract will be changed.

PROPOSED: Scan accessible JinnZ2-owned default-branch snapshots for `agent_preflight` references, inspect executable consumers and documented commands, and deliver one canonical CSV table with source-pinned evidence and explicit coverage limitations.

OBSERVED: Inventory results are not yet collected. Unknown consumers and runtime behavior remain VOID.
