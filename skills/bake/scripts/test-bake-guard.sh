#!/bin/bash
export BAKE_NOTIFY=0
set -u

GUARD="$(cd "$(dirname "$0")" && pwd)/bake-guard.py"
PY="/usr/bin/python3"
TMPROOT="$(mktemp -d)"
trap 'rm -rf "$TMPROOT"' EXIT

FAIL_COUNT=0

pass() { echo "PASS $1"; }
fail() { echo "FAIL $1 ($2)"; FAIL_COUNT=$((FAIL_COUNT+1)); }

run_guard() {
  local runs_dir="$1"
  local stdin_json="$2"
  BAKE_RUNS_DIR="$runs_dir" "$PY" "$GUARD" <<< "$stdin_json"
}

json_get() {
  # $1 = json string, $2 = python expression on obj (e.g. "obj.get('decision')")
  "$PY" -c "
import json, sys
raw = sys.argv[1]
try:
    obj = json.loads(raw) if raw.strip() else {}
except Exception:
    obj = {}
print(eval(sys.argv[2]))
" "$1" "$2"
}

state_get() {
  # $1 = state file path, $2 = python expression on obj
  "$PY" -c "
import json, sys
with open(sys.argv[1]) as f:
    obj = json.load(f)
print(eval(sys.argv[2]))
" "$1" "$2"
}

# ---------- 1. no-state ----------
{
  RUNS="$TMPROOT/1"
  mkdir -p "$RUNS"
  OUT="$(run_guard "$RUNS" '{"session_id":"sess-nostate","cwd":"/tmp"}')"
  if [ -z "$OUT" ]; then
    pass "no-state"
  else
    fail "no-state" "stdout not empty: $OUT"
  fi
}

# ---------- 2. block-unticked ----------
{
  RUNS="$TMPROOT/2"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/2/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
# Bake

## Rubric
- [ ] first unticked line
- [x] a ticked line
- [ ] second unticked line

## Decisions
nothing here
EOF
  SID="sess-block"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"still working\"}")"
  DECISION="$(json_get "$OUT" "obj.get('decision')")"
  REASON="$(json_get "$OUT" "obj.get('reason','')")"
  BLOCKS="$(state_get "$RUNS/$SID.json" "obj.get('blocks')")"
  if [ "$DECISION" = "block" ] && echo "$REASON" | grep -qF "first unticked line" && echo "$REASON" | grep -qF "second unticked line" && [ "$BLOCKS" = "1" ]; then
    pass "block-unticked"
  else
    fail "block-unticked" "decision=$DECISION blocks=$BLOCKS reason_has_lines=$(echo "$REASON" | grep -qF 'first unticked line' && echo y || echo n)"
  fi
}

# ---------- 3. promise-no-check ----------
{
  RUNS="$TMPROOT/3"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/3/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-promise-nocheck"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"<promise>RUBRIC PASSES</promise>\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  MSG="$(json_get "$OUT" "obj.get('systemMessage','')")"
  ACTIVE="$(state_get "$RUNS/$SID.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && echo "$MSG" | grep -qi "rubric passes" && [ "$ACTIVE" = "False" ]; then
    pass "promise-no-check"
  else
    fail "promise-no-check" "has_decision=$HAS_DECISION msg=$MSG active=$ACTIVE"
  fi
}

# ---------- 4. promise-check-fails ----------
{
  RUNS="$TMPROOT/4"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/4/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-promise-checkfail"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "check": "sh -c 'echo boom; exit 3'", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"<promise>RUBRIC PASSES</promise>\"}")"
  DECISION="$(json_get "$OUT" "obj.get('decision')")"
  REASON="$(json_get "$OUT" "obj.get('reason','')")"
  BLOCKS="$(state_get "$RUNS/$SID.json" "obj.get('blocks')")"
  if [ "$DECISION" = "block" ] && echo "$REASON" | grep -qi "check command failed" && [ "$BLOCKS" = "1" ]; then
    pass "promise-check-fails"
  else
    fail "promise-check-fails" "decision=$DECISION blocks=$BLOCKS reason=$REASON"
  fi
}

# ---------- 5. brake ----------
{
  RUNS="$TMPROOT/5"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/5/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-brake"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"stopping. <brake>money leaves an account</brake> done\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  MSG="$(json_get "$OUT" "obj.get('systemMessage','')")"
  ACTIVE="$(state_get "$RUNS/$SID.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && echo "$MSG" | grep -qi "brake" && [ "$ACTIVE" = "False" ]; then
    pass "brake"
  else
    fail "brake" "has_decision=$HAS_DECISION msg=$MSG active=$ACTIVE"
  fi
}

# ---------- 6. budget-spent ----------
{
  RUNS="$TMPROOT/6"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/6/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-budget"
  STARTED="$($PY -c 'from datetime import datetime, timezone, timedelta; print((datetime.now(timezone.utc)-timedelta(hours=10)).strftime("%Y-%m-%dT%H:%M:%SZ"))')"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$STARTED", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"still going\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  MSG="$(json_get "$OUT" "obj.get('systemMessage','')")"
  ACTIVE="$(state_get "$RUNS/$SID.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && echo "$MSG" | grep -qi "budget" && [ "$ACTIVE" = "False" ]; then
    pass "budget-spent"
  else
    fail "budget-spent" "has_decision=$HAS_DECISION msg=$MSG active=$ACTIVE"
  fi
}

# ---------- 7. max-blocks ----------
{
  RUNS="$TMPROOT/7"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/7/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-maxblocks"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 600, "bake_md": "$BAKE_MD", "blocks": 20, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"last_assistant_message\":\"still going\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  MSG="$(json_get "$OUT" "obj.get('systemMessage','')")"
  ACTIVE="$(state_get "$RUNS/$SID.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && echo "$MSG" | grep -qi "max blocks" && [ "$ACTIVE" = "False" ]; then
    pass "max-blocks"
  else
    fail "max-blocks" "has_decision=$HAS_DECISION msg=$MSG active=$ACTIVE"
  fi
}

# ---------- 8. transcript-fallback ----------
{
  RUNS="$TMPROOT/8"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/8/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  SID="sess-transcript"
  cat > "$RUNS/$SID.json" << EOF
{"active": true, "session_id": "$SID", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  TRANSCRIPT="$TMPROOT/8/transcript.jsonl"
  cat > "$TRANSCRIPT" << 'EOF'
{"type":"user","message":{"role":"user","content":"hello"}}
{"type":"assistant","message":{"role":"assistant","content":[{"type":"text","text":"working on it"}]}}
{"type":"assistant","message":{"role":"assistant","content":[{"type":"text","text":"<promise>RUBRIC PASSES</promise>"}]}}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"$SID\",\"cwd\":\"/tmp\",\"transcript_path\":\"$TRANSCRIPT\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  ACTIVE="$(state_get "$RUNS/$SID.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && [ "$ACTIVE" = "False" ]; then
    pass "transcript-fallback"
  else
    fail "transcript-fallback" "has_decision=$HAS_DECISION active=$ACTIVE"
  fi
}

# ---------- 9. cwd-fallback ----------
{
  RUNS="$TMPROOT/9"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/9/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  CWD_DIR="/tmp/some_project"
  SLUG="tmp_some_project"
  cat > "$RUNS/$SLUG.json" << EOF
{"active": true, "session_id": "tmp_some_project", "started_at": "$($PY -c 'from datetime import datetime, timezone; print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))')", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"sess-not-on-disk\",\"cwd\":\"$CWD_DIR\",\"last_assistant_message\":\"still working\"}")"
  DECISION="$(json_get "$OUT" "obj.get('decision')")"
  BLOCKS="$(state_get "$RUNS/$SLUG.json" "obj.get('blocks')")"
  if [ "$DECISION" = "block" ] && [ "$BLOCKS" = "1" ] && [ ! -f "$RUNS/sess-not-on-disk.json" ]; then
    pass "cwd-fallback"
  else
    fail "cwd-fallback" "decision=$DECISION blocks=$BLOCKS"
  fi
}

# ---------- 10. stale-slug-no-block ----------
{
  RUNS="$TMPROOT/10"
  mkdir -p "$RUNS"
  BAKE_MD="$TMPROOT/10/BAKE.md"
  cat > "$BAKE_MD" << 'EOF'
## Rubric
- [ ] a line
EOF
  CWD_DIR="/tmp/stale_project"
  SLUG="tmp_stale_project"
  OLD="$($PY -c 'from datetime import datetime, timezone, timedelta; print((datetime.now(timezone.utc)-timedelta(hours=10)).strftime("%Y-%m-%dT%H:%M:%SZ"))')"
  cat > "$RUNS/$SLUG.json" << EOF
{"active": true, "session_id": "$SLUG", "started_at": "$OLD", "budget_minutes": 60, "bake_md": "$BAKE_MD", "blocks": 0, "max_blocks": 20}
EOF
  OUT="$(run_guard "$RUNS" "{\"session_id\":\"sess-fresh\",\"cwd\":\"$CWD_DIR\",\"last_assistant_message\":\"still working\"}")"
  HAS_DECISION="$(json_get "$OUT" "'decision' in obj")"
  ACTIVE="$(state_get "$RUNS/$SLUG.json" "obj.get('active')")"
  if [ "$HAS_DECISION" = "False" ] && [ "$ACTIVE" = "False" ]; then
    pass "stale-slug-no-block"
  else
    fail "stale-slug-no-block" "has_decision=$HAS_DECISION active=$ACTIVE"
  fi
}

if [ "$FAIL_COUNT" -gt 0 ]; then
  exit 1
else
  exit 0
fi
