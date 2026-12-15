#!/usr/bin/env bash
# WO-M3x: reproduce all four suite/module combinations plus the B/A LABEL-omit variant.
# Usage: run_crossrun.sh /path/to/JinnZ2-clone OUTPUT_DIR
# Needs: git, python3 (3.8+). Runs read-only against the two pinned commits via worktrees.
set -euo pipefail
REPO=$(cd "$1" && pwd); OUT=$(mkdir -p "$2" && cd "$2" && pwd)
HERE=$(cd "$(dirname "$0")" && pwd)
A_SHA=e0ccff9fb8a32c7f73c935196db2e241d0103417
B_SHA=265ee51374c87d7e69ddd64584a1709b2f9eb3b0
git -C "$REPO" worktree add --detach "$OUT/A" "$A_SHA"
git -C "$REPO" worktree add --detach "$OUT/B" "$B_SHA"
check() { echo "$2  $1" | sha256sum -c -; }
check "$OUT/A/tools/agent_preflight.py" 00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800
check "$OUT/B/tools/agent_preflight.py" adc10d1c8d5ac30fd4b05963bb114f6f63e8e3bd49ef126ab0c81db85c88b74e
check "$OUT/A/audit/wo-m3/expectations.json" 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
check "$OUT/B/tools/fixtures/wo_g1_expectations.json" 8218147dda2aaa10821267dfadab72c8bcecb87e7e1452a51adc2e0e41b7716b

# A-suite on A-module (native)
(cd "$OUT/A/tools/assignment_fixture_harness" && python3 test_assignment_records.py \
  --tool "$OUT/A/tools/agent_preflight.py" --expectations "$OUT/A/audit/wo-m3/expectations.json" \
  --output "$OUT/AA") > "$OUT/AA.log" 2>&1 || true
# A-suite on B-module (adapter)
(cd "$OUT/A/tools/assignment_fixture_harness" && WO_M3X_TARGET_MODULE="$OUT/B/tools/agent_preflight.py" \
  WO_M3X_RAW_DIR="$OUT/AB.raw" python3 test_assignment_records.py \
  --tool "$HERE/adapters/a_suite_to_b_module.py" --expectations "$OUT/A/audit/wo-m3/expectations.json" \
  --output "$OUT/AB") > "$OUT/AB.log" 2>&1 || true
# B-suite on B-module (native)
(cd "$OUT/B" && python3 tools/agent_preflight_g1_fixtures.py --module "$OUT/B/tools/agent_preflight.py" \
  --output "$OUT/BB.json" --keep-repos "$OUT/BB.inputs") > "$OUT/BB.log" 2>&1 || true
# B-suite on A-module (adapter, faithful LABEL mapping)
(cd "$OUT/B" && WO_M3X_TARGET_MODULE="$OUT/A/tools/agent_preflight.py" WO_M3X_RAW_DIR="$OUT/BA.raw" \
  python3 tools/agent_preflight_g1_fixtures.py --module "$HERE/adapters/b_suite_to_a_module.py" \
  --output "$OUT/BA.json" --keep-repos "$OUT/BA.inputs") > "$OUT/BA.log" 2>&1 || true
# B-suite on A-module (adapter, variant: LABEL namespace omitted)
(cd "$OUT/B" && WO_M3X_LABEL_NAMESPACE=omit WO_M3X_TARGET_MODULE="$OUT/A/tools/agent_preflight.py" \
  WO_M3X_RAW_DIR="$OUT/BA_labelomit.raw" python3 tools/agent_preflight_g1_fixtures.py \
  --module "$HERE/adapters/b_suite_to_a_module.py" --output "$OUT/BA_labelomit.json" \
  --keep-repos "$OUT/BA_labelomit.inputs") > "$OUT/BA_labelomit.log" 2>&1 || true

E_A="$OUT/A/audit/wo-m3/expectations.json"
python3 "$HERE/tools/collect_results.py" a-suite "$OUT/AA/run-0001" "$E_A" "A-suite on A-module" "$OUT/res_AA"
python3 "$HERE/tools/collect_results.py" a-suite "$OUT/AB/run-0001" "$E_A" "A-suite on B-module (adapter)" "$OUT/res_AB"
python3 "$HERE/tools/collect_results.py" b-suite "$OUT/BB.json" "B-suite on B-module" "$OUT/res_BB"
python3 "$HERE/tools/collect_results.py" b-suite "$OUT/BA.json" "B-suite on A-module (adapter)" "$OUT/res_BA"
python3 "$HERE/tools/collect_results.py" b-suite "$OUT/BA_labelomit.json" "B-suite on A-module (adapter, LABEL omitted)" "$OUT/res_BA_labelomit"
python3 "$HERE/tools/expectation_diff.py" "$E_A" "$OUT/B/tools/fixtures/wo_g1_expectations.json" > "$OUT/expectation_diff.json"
echo "done: $OUT"
