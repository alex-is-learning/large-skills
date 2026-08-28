#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys
import tempfile
import traceback
from datetime import datetime, timezone


def log(state_dir, session_id, decision, detail):
    try:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        sid = (session_id or "")[:8]
        with open(os.path.join(state_dir, "guard.log"), "a") as f:
            f.write("%s %s %s %s\n" % (ts, sid, decision, detail))
    except Exception:
        pass


def to_str(x):
    if x is None:
        return ""
    if isinstance(x, bytes):
        try:
            return x.decode("utf-8", errors="replace")
        except Exception:
            return str(x)
    return str(x)


def parse_iso(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def minutes_used(started_at):
    if not started_at:
        return 0
    try:
        started = parse_iso(started_at)
        now = datetime.now(timezone.utc)
        return int((now - started).total_seconds() / 60.0)
    except Exception:
        return 0


def write_state_atomic(path, state):
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".tmp-", suffix=".json")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(state, f, indent=2)
        os.replace(tmp, path)
    except Exception:
        try:
            os.remove(tmp)
        except Exception:
            pass
        raise


def get_last_lines(path, n=300):
    try:
        with open(path, "r", errors="replace") as f:
            lines = f.readlines()
        return lines[-n:]
    except Exception:
        return []


def get_last_assistant_text(transcript_path):
    lines = get_last_lines(transcript_path, 300)
    for line in reversed(lines):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        msg = obj.get("message")
        is_assistant = obj.get("type") == "assistant"
        if not is_assistant and isinstance(msg, dict) and msg.get("role") == "assistant":
            is_assistant = True
        if not is_assistant:
            continue
        content = None
        if isinstance(msg, dict) and "content" in msg:
            content = msg.get("content")
        elif "content" in obj:
            content = obj.get("content")
        if content is None:
            continue
        if isinstance(content, str):
            if content:
                return content
            continue
        if isinstance(content, list):
            text = ""
            for block in content:
                if isinstance(block, dict) and block.get("type") == "text":
                    text = block.get("text", "")
            if text:
                return text
    return ""


def parse_unticked(bake_md):
    if not bake_md or not os.path.exists(bake_md):
        return []
    try:
        with open(bake_md, "r", errors="replace") as f:
            lines = f.readlines()
    except Exception:
        return []
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^##\s*rubric\b", line.strip(), re.IGNORECASE):
            start = i + 1
            break
    if start is None:
        return []
    unticked = []
    for line in lines[start:]:
        if re.match(r"^##\s", line):
            break
        m = re.match(r"^\s*[-*] \[ \] (.*)$", line.rstrip("\n"))
        if m:
            unticked.append(m.group(1).strip())
    return unticked


def block_json(blocks, max_blocks, minutes, budget_minutes, reason):
    return {
        "decision": "block",
        "reason": reason,
        "systemMessage": "\U0001f501 bake guard: block %d of %d · %d of %s min" % (
            blocks, max_blocks, minutes, ("?" if budget_minutes is None else budget_minutes)
        ),
    }


def notify_done(outcome, cwd, detail=""):
    if os.environ.get("BAKE_NOTIFY") == "0":
        return
    try:
        subprocess.Popen(
            ["/usr/bin/python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "bake-done-notify.py"), outcome, cwd or "", detail],
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
        )
    except Exception:
        pass


def cwd_slug(cwd):
    if not cwd:
        return None
    s = cwd
    if s.startswith("/"):
        s = s[1:]
    s = s.replace("/", "_")
    return s if s else None


def find_state_path(state_dir, session_id, cwd):
    primary = os.path.join(state_dir, "%s.json" % session_id)
    if os.path.exists(primary):
        return primary, None
    slug = cwd_slug(cwd)
    if slug:
        fallback = os.path.join(state_dir, "%s.json" % slug)
        if os.path.exists(fallback):
            return fallback, slug
    return None, None


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        data = {}

    session_id = data.get("session_id") or "unknown"
    cwd_field = data.get("cwd")
    state_dir = os.environ.get("BAKE_RUNS_DIR") or os.path.expanduser("~/.bake-runs")
    os.makedirs(state_dir, exist_ok=True)

    state_path, via_slug = find_state_path(state_dir, session_id, cwd_field)
    if state_path is None:
        log(state_dir, session_id, "no state", "")
        return

    try:
        with open(state_path) as f:
            state = json.load(f)
    except Exception:
        log(state_dir, session_id, "no state", "unreadable state file")
        return

    if not state.get("active", False):
        log(state_dir, session_id, "inactive", "")
        return

    # The cwd-slug fallback is for Codex, which does not key state by the hook's
    # session_id. Only honour a slug-keyed file that was itself armed as that slug
    # (session_id == slug), so a stray file cannot block an unrelated session in
    # the same directory. Over-budget slug files are already released by step 5.
    if via_slug and state.get("session_id") != via_slug:
        log(state_dir, session_id, "no state", "slug file not slug-armed")
        return

    message = data.get("last_assistant_message") or ""
    if not message:
        transcript_path = data.get("transcript_path")
        if transcript_path:
            message = get_last_assistant_text(transcript_path)

    bake_md = state.get("bake_md")
    max_blocks = state.get("max_blocks", 20)
    blocks = state.get("blocks", 0)
    budget_minutes = state.get("budget_minutes")
    started_at = state.get("started_at")

    # 3. brake
    bm = re.search(r"<brake>(.*?)</brake>", message, re.DOTALL | re.IGNORECASE)
    if bm:
        inner = " ".join(bm.group(1).split())[:200]
        state["active"] = False
        write_state_atomic(state_path, state)
        out = {"systemMessage": "\U0001f6d1 bake guard: brake — %s" % inner}
        print(json.dumps(out))
        log(state_dir, session_id, "brake", inner[:80])
        notify_done("brake", data.get("cwd"), inner)
        return

    # 4. promise
    pm = re.search(r"<promise>(.*?)</promise>", message, re.DOTALL | re.IGNORECASE)
    is_promise = False
    if pm:
        inner_p = " ".join(pm.group(1).split())
        if inner_p.upper() == "RUBRIC PASSES":
            is_promise = True

    if is_promise:
        check = state.get("check")
        if check:
            cwd = data.get("cwd") or (os.path.dirname(bake_md) if bake_md else None)
            try:
                result = subprocess.run(
                    check, shell=True, cwd=cwd, capture_output=True, text=True, timeout=120
                )
                if result.returncode != 0:
                    blocks += 1
                    state["blocks"] = blocks
                    write_state_atomic(state_path, state)
                    out_tail = (to_str(result.stdout) + to_str(result.stderr))[-2000:]
                    reason = (
                        "Bake guard: the check command failed (exit %d). Fix it, re-run it, then write the promise again.\n\n"
                        "Command: %s\n\nOutput (tail):\n%s" % (result.returncode, check, out_tail)
                    )
                    out = block_json(blocks, max_blocks, minutes_used(started_at), budget_minutes, reason)
                    print(json.dumps(out))
                    log(state_dir, session_id, "block", "check failed exit %d" % result.returncode)
                    return
            except subprocess.TimeoutExpired as e:
                blocks += 1
                state["blocks"] = blocks
                write_state_atomic(state_path, state)
                out_tail = (to_str(e.stdout) + to_str(e.stderr))[-2000:]
                reason = (
                    "Bake guard: the check command failed (exit timeout). Fix it, re-run it, then write the promise again.\n\n"
                    "Command: %s\n\nOutput (tail):\n%s" % (check, out_tail)
                )
                out = block_json(blocks, max_blocks, minutes_used(started_at), budget_minutes, reason)
                print(json.dumps(out))
                log(state_dir, session_id, "block", "check timeout")
                return

        state["active"] = False
        write_state_atomic(state_path, state)
        out = {"systemMessage": "✅ bake guard: rubric passes"}
        print(json.dumps(out))
        log(state_dir, session_id, "promise-pass", "")
        notify_done("promise-pass", data.get("cwd"))
        return

    # 5. budget
    minutes_elapsed = None
    if started_at and budget_minutes is not None:
        try:
            started = parse_iso(started_at)
            now = datetime.now(timezone.utc)
            minutes_elapsed = (now - started).total_seconds() / 60.0
        except Exception:
            minutes_elapsed = None

    if minutes_elapsed is not None and minutes_elapsed > budget_minutes:
        state["active"] = False
        write_state_atomic(state_path, state)
        out = {"systemMessage": "⏱ bake guard: budget spent (%s min)" % budget_minutes}
        print(json.dumps(out))
        log(state_dir, session_id, "budget-spent", "%.1f > %s" % (minutes_elapsed, budget_minutes))
        notify_done("budget-spent", data.get("cwd"), "%s min" % budget_minutes)
        return

    # 6. max blocks
    if blocks >= max_blocks:
        state["active"] = False
        write_state_atomic(state_path, state)
        out = {"systemMessage": "\U0001f6d1 bake guard: max blocks reached"}
        print(json.dumps(out))
        log(state_dir, session_id, "max-blocks", "%d/%d" % (blocks, max_blocks))
        notify_done("max-blocks", data.get("cwd"), "%d blocks" % blocks)
        return

    # 7. block
    blocks += 1
    state["blocks"] = blocks
    write_state_atomic(state_path, state)

    unticked_lines = parse_unticked(bake_md)
    if unticked_lines:
        unticked_text = "\n".join("- %s" % t for t in unticked_lines)
    else:
        unticked_text = "- (no rubric lines found under ## Rubric)"

    reason = (
        "Bake guard: the user pre-authorised continuation and is not reading. Do not hand back. "
        "Continue with the next unticked rubric line in %s.\n\n"
        "Unticked:\n%s\n\n"
        "Exit only by (a) running the fresh-context reviewer, ticking the lines it passes, and writing "
        "<promise>RUBRIC PASSES</promise>, or (b) a real brake — money leaves an account, a message reaches "
        "a third party, deletion with no backup — written as <brake>reason</brake>. A design pick is not a "
        "brake: choose by stated criteria, log the alternates under Decisions, continue. Never end a turn "
        "with \"say X and I will do Y\". Do Y."
    ) % (bake_md, unticked_text)

    out = block_json(blocks, max_blocks, minutes_used(started_at), budget_minutes, reason)
    print(json.dumps(out))
    log(state_dir, session_id, "block", "%d/%d" % (blocks, max_blocks))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        try:
            state_dir = os.environ.get("BAKE_RUNS_DIR") or os.path.expanduser("~/.bake-runs")
            os.makedirs(state_dir, exist_ok=True)
            ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            with open(os.path.join(state_dir, "guard.log"), "a") as f:
                f.write("%s unknown error\n" % ts)
                f.write(traceback.format_exc())
                f.write("\n")
        except Exception:
            pass
    sys.exit(0)
