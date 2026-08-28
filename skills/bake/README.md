# bake — the Stop-hook guard

`SKILL.md` is the protocol. `scripts/` holds the enforcement.

## What the guard does

`scripts/bake-guard.py` is a Stop hook. It runs each time the agent tries to end its turn. If a bake is armed for this session, the guard reads the last assistant message and decides:

| Last message contains | Result |
|---|---|
| `<promise>RUBRIC PASSES</promise>` | Runs the optional `check` command. If it exits 0 (or there is none), the run is released. |
| `<brake>reason</brake>` | The run is released. A brake is a real stop: money, a third party, an unbacked deletion. |
| Neither | The stop is refused. The unticked `- [ ]` lines under `## Rubric` in `BAKE.md` are fed back as the next prompt. |

Two more releases: the hour budget is spent, or the block count reaches `max_blocks`. Every release runs `scripts/bake-done-notify.py`. Every decision is logged to `~/.bake-runs/guard.log`.

The guard works under Claude Code and Codex CLI. Both send the same stdin JSON and accept the same `{"decision":"block","reason":"…"}` output.

## Register it

Copy this folder to `~/.claude/skills/bake/`. Then add the hook.

**Claude Code** — `~/.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 /Users/YOU/.claude/skills/bake/scripts/bake-guard.py",
            "timeout": 150
          }
        ]
      }
    ]
  }
}
```

**Codex CLI** — `$CODEX_HOME/hooks.json` (usually `~/.codex/hooks.json`; run `echo $CODEX_HOME` if your terminal app overrides it). Set `[features] hooks = true` in `config.toml`.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 /Users/YOU/.claude/skills/bake/scripts/bake-guard.py",
            "timeout": 150
          }
        ]
      }
    ]
  }
}
```

Codex skips a hook it has not trusted. Trust it once with `/hooks` in the TUI. Do this again after any change to the hook's command or position. Headless `codex exec` runs need `< /dev/null`.

## Arm it

The skill does this at the start of each run. To arm by hand:

```bash
SID=${CLAUDE_CODE_SESSION_ID:-$(pwd | sed 's#^/##; s#/#_#g')}
mkdir -p ~/.bake-runs && cat > ~/.bake-runs/$SID.json <<EOF
{"active": true, "session_id": "$SID", "started_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
 "budget_minutes": 360, "bake_md": "/abs/path/BAKE.md", "check": "", "blocks": 0, "max_blocks": 20}
EOF
```

`check` is optional: a shell command that must exit 0 before a promise releases the run. Under Codex the state file is keyed by the cwd slug (the fallback above), so run one bake per workspace at a time. Set `BAKE_RUNS_DIR` to move the state directory.

To disarm by hand: set `"active": false` in the state file, or delete it.

## The notifier

`scripts/bake-done-notify.py` plays a sound three times, shows a macOS notification (needs `terminal-notifier`), and sends an email. Configure it with environment variables in the shell that starts the agent:

| Variable | Meaning | Default |
|---|---|---|
| `BAKE_NOTIFY` | `0` silences the notifier | unset |
| `BAKE_NOTIFY_SOUND` | Sound file for `afplay` | `/System/Library/Sounds/Hero.aiff` |
| `BAKE_NOTIFY_EMAIL` | Recipient address. Unset = no email | unset |
| `BAKE_GMAIL_TOKEN_JSON` | Path to a Gmail OAuth token file | unset |

The token file has this shape (the format workspace-mcp writes):

```json
{"token_uri": "https://oauth2.googleapis.com/token", "client_id": "…", "client_secret": "…", "refresh_token": "…"}
```

The file is read only. The refresh token is exchanged in memory for an access token, and the mail is sent through the Gmail API to and from the same address.

## Test

```bash
bash skills/bake/scripts/test-bake-guard.sh
```

Ten cases: no state, block on unticked lines, promise with and without a check, brake, budget spent, max blocks, transcript fallback, cwd-slug fallback, stale slug file. Expect ten `PASS` lines. The test sets `BAKE_NOTIFY=0`, so it makes no sound.
