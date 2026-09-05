---
name: bake
description: Turn a task or ramble into a long autonomous run — extract a checkable rubric, work in phases, loop implement→verify with fresh-context reviewers until the rubric passes, and come back only when done or genuinely blocked. Use when the user says /bake, "bake this", "long-run this", or hands over any task that plausibly needs more than ~15 minutes of autonomous work.
---

# /bake — the long-run protocol

Loop engineering, applied: the user stops being the prompter. You are the loop. You prompt yourself (and your subagents) until the rubric passes. The unit of interaction is the *finished outcome*, not the next step.

This composes with, not replaces, any "talk it through first" rule in the user's `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex). Talk-before-building still wins: if the user is thinking out loud, this skill does not apply.

## 1. Brief (visible, once, at the top)

Extract from the request and state in ≤8 lines:

- **Goal** — what exists when this is done.
- **Rubric** — 3–7 binary, checkable criteria ("done when"). If the request gave none, write them yourself and mark them as assumptions. Sort each criterion as you write it: **mechanical** (a command, a file check, a rendered output you can inspect) or **judgement** (design, copy, tone). Mechanical drives the loop; judgement routes to the taste brake. Never mislabel one as the other.
- **Your call** — assumptions you make instead of asking.
- **Don't touch** — constraints.
- **Phases** — the plan, one line each.
- **Budget** — hours for the whole project, not the phase (default 6). The rubric is the shipped end state. One phase per brief is why runs used to stop after an hour and hand the next phase back as a question.
- **Paste this** — if the harness has a persistent goal-check mode (Claude Code `/goal`), print the exact `/goal <rubric in one line>` command for the user to type before they walk away. Codex has no `/goal`; omit the line there.

Then run. Do not wait for approval of the brief.

## 2. Externalise state

Always. Write `BAKE.md` in the project folder (or a scratch folder if the work lives nowhere) from the template at the end of this file. Then arm the **bake guard**. The guard is a Stop hook (`scripts/bake-guard.py` in this skill folder) that refuses to let the session end while rubric lines are unticked. Arm it by writing the state file:

```bash
SID=${CLAUDE_CODE_SESSION_ID:-$(pwd | sed 's#^/##; s#/#_#g')}
mkdir -p ~/.bake-runs && cat > ~/.bake-runs/$SID.json <<EOF
{"active": true, "session_id": "$SID", "started_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
 "budget_minutes": 360, "bake_md": "/abs/path/BAKE.md", "check": "", "blocks": 0, "max_blocks": 20}
EOF
```

`check` is optional: a shell command that must exit 0 before the guard lets the run finish (a test suite, a build). Under Codex there is no session-id variable in the shell, so the file is keyed by the cwd slug (the `SID` fallback above) and the guard finds it from the hook's `cwd`. One bake per workspace at a time under Codex. Codex reads hooks from `$CODEX_HOME/hooks.json`; check `echo $CODEX_HOME` if your terminal app overrides it. Codex skips a hook it has not trusted: trust it once with `/hooks` in the TUI, and again after any change to the hook's command or position. Headless runs need `< /dev/null`.

When the guard releases a run (promise, brake, budget, max blocks) it runs `scripts/bake-done-notify.py`: a sound, a macOS notification, and an optional email. No action is needed from the run itself. While the guard is armed, a stop without `<promise>RUBRIC PASSES</promise>` or `<brake>…</brake>` in the final message is refused, and the unticked lines are fed back as the next prompt. Tick lines in `BAKE.md` (`- [x]`) only after the reviewer passes them. Update the Log and Decisions as you go. After any context compaction, re-read `BAKE.md` before you continue. Compaction dilutes instructions; the file is the durable memory.

## 3. Work in phases

- **Under Claude Code, implement the work yourself.** Do not delegate implementation or codebase investigation to a subagent: the session model is the strongest one available, and every handoff loses context. Spawn a subagent only for the fresh-context reviewer in §5, or for a truly independent parallel phase.
- **Under Codex (handover runs), cheap implementers still apply:** sonnet-tier implements, the strongest model reviews.
- **Reviewers are always a different agent instance.** The model that wrote the code is too nice grading its own homework. Independence is the point, not extra intelligence. For high-stakes checks (security, money, outward-facing) run the reviewer at a stronger model or higher effort than the implementer.
- Fan out parallel agents only for phases that share no files. Use Workflow for big fan-outs (only when the user has opted in per the Workflow rules). If parallel agents mutate files in the same repo, give each `isolation: worktree` and merge afterwards.
- Long shell jobs (builds, renders, transcriptions) run as background tasks; keep working on another phase meanwhile.
- Verbose output goes to log files in the scratchpad; read back only tails/summaries.

## 4. Verify by exercising, per phase

Run it, click it (browser tools), screenshot it, render it. Never assert done without having exercised the change. QC any generated visuals or documents by looking at the rendered output.

## 5. The loop

When you believe the whole thing is done:

1. Spawn a **fresh-context reviewer subagent** given ONLY the rubric + how to check each criterion (paths, commands, URLs). It must return pass/fail per criterion with evidence.
2. Any fail → fix → re-verify that criterion → re-run the reviewer.
3. **Stagnation brake:** 3 consecutive loops with no criterion flipping to pass → stop, come back with the specific blocker and what you tried. Never loop blind.
4. **Taste brake (anti-loopmaxxing):** if the outcome is judgement-based (design, copy, tone) rather than checkable, do not iterate solo. Do diverge-before-converge (3–4 distinct options) and bring those back instead.

## 6. Decisions: batch, don't bounce

Exactly three brakes stop a run: money leaves an account, a message or publish reaches a third party, deletion with no backup. Write a brake as `<brake>reason</brake>` and stop. Everything else is pre-authorised and never a question, including: merging, deploying the user's own sites, API changes, refund code, a design pick (choose by stated criteria, log the alternates), and an eyeball request (return only, never mid-run). A scope fork is a decision too: take the reading closest to the brief, log it, continue. Every decision goes in the Decisions table in `BAKE.md`: decision, default taken, how to reverse. Never end a turn with "say X and I will do Y". Do Y. Inside a run, any "one next action for the reader" rule points at you, not at the user.

## 7. Return

One message: what shipped (with how to see it), the rubric line-by-line with pass/fail evidence, decisions taken, one next action. Commit any changed repos. **The last line of the return is `<promise>RUBRIC PASSES</promise>`.** That is what releases the bake guard. Write it only when every rubric line is ticked. A false promise is the one thing the loop cannot catch.

Two extra lines the return must carry:

- **"Done" is a claim, not proof.** A loop running unattended is a loop making mistakes unattended. Name the ONE thing the user must personally eyeball to confirm the run (open this page, look at this render, read this paragraph). The highest-leverage human check, not a full audit.
- **Pay down intent debt.** If the run had to re-derive non-obvious project knowledge (a convention, a gotcha, a recipe), write it into that project's CLAUDE.md (or AGENTS.md under Codex) or a skill in the same turn so the next run does not guess. One-off trivia does not qualify; anything a future run would re-derive does.

## Suggest the harness loop when it fits

The bake guard is the braces. A persistent goal check (Claude Code `/goal`) is the belt: the brief prints the exact `/goal <rubric in one line>` for the user to type, and the harness then re-checks after every turn with a small model. Both together cover a guard that was never armed and a promise written too early.

If the task is inherently recurring (a daily triage, a weekly report, anything with "every"), suggest a scheduled run at the end. A bake that is really an automation must not need re-commissioning each time.

## Appendix — BAKE.md template

```markdown
# BAKE — <task> (<date>)
Goal: …
Budget: <n> hours, started <ISO time>
Paste this before you walk away: /goal <rubric in one line>
Your call: …
Don't touch: …

## Rubric
- [ ] <mechanical criterion — how to check it>
- [ ] …

## Phases
1. …

## Decisions
| Decision | Default taken | How to reverse |
|---|---|---|

## Log
- <time> …
```
