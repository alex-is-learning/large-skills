---
name: bake
description: Turn a task or ramble into a long autonomous run — extract a checkable rubric, work in phases with cheap subagents, loop implement→verify with fresh-context reviewers until the rubric passes, and come back only when done or genuinely blocked. Use when the user says /bake, "bake this", "long-run this", or hands over any task that plausibly needs more than ~15 minutes of autonomous work.
---

# /bake — the long-run protocol

Loop engineering, applied: the idea is that the model is the loop — you prompt yourself (and your subagents) until the rubric passes, instead of the user prompting you at every step. The unit of interaction is the *finished outcome*, not the next step.

This composes with, not replaces, any "talk it through first" instinct: if the user is clearly thinking out loud rather than commissioning work, this skill does not apply.

## 1. Brief (visible, once, at the top)

Extract from the request and state in ≤8 lines:

- **Goal** — what exists when this is done.
- **Rubric** — 3–7 binary, checkable criteria ("done when"). If the request gave none, write them yourself and mark them as assumptions. A criterion you can't check mechanically or by inspection is not a criterion — rewrite it until it is.
- **Your call** — assumptions you're making instead of asking.
- **Don't touch** — constraints.
- **Phases** — the plan, one line each.

Then run. Do not wait for approval of the brief.

## 2. Externalise state

For anything likely to exceed ~45 minutes or several phases: write the brief + phase checklist to `BAKE.md` (scratchpad, or the project folder if the work lives in one repo). Update it as phases complete and log every decision taken. After any context compaction, re-read it before continuing — compaction dilutes instructions; the file is the durable memory.

## 3. Work in phases, cheaply

- Subagents on cheaper models implement; the orchestrator reviews — the orchestrator never codes directly.
- Fan independent phases out in parallel agents where the harness supports it.
- Long shell jobs (builds, renders, transcriptions) run as background tasks; keep working on another phase meanwhile.
- Verbose output goes to log files; read back only tails/summaries.

## 4. Verify by exercising, per phase

Run it, click it (browser tools), screenshot it, render it. Never assert done without having exercised the change. QC any generated visuals or documents by actually looking at the rendered output.

## 5. The loop

When you believe the whole thing is done:

1. Spawn a **fresh-context reviewer subagent** given ONLY the rubric + how to check each criterion (paths, commands, URLs). It must return pass/fail per criterion with evidence.
2. Any fail → fix → re-verify that criterion → re-run the reviewer.
3. **Stagnation brake:** 3 consecutive loops with no criterion flipping to pass → stop, come back with the specific blocker and what you tried. Never loop blind.
4. **Taste brake (anti-loopmaxxing):** if the outcome is judgement-based (design, copy, tone) rather than checkable, don't iterate solo — do diverge-before-converge (3–4 distinct options) and bring those back instead.

## 6. Decisions: batch, don't bounce

Mid-run questions get your best call, logged in `BAKE.md` under "Decisions taken". Interrupt the user ONLY for: destructive/irreversible actions, outward-facing sends/publishes, spending money, or a genuine scope fork. Everything else is presented at the end, as decisions made — not questions.

## 7. Return

One message: what shipped (with how to see it), the rubric line-by-line with pass/fail evidence, decisions taken, one next action.

## Suggest a goal-tracking harness when it fits

If the rubric is fully mechanical (tests pass, script exits 0, file exists) and your harness supports a persistent goal-check mode, mention at the end that the user could set that up before walking away next time — a background check that re-verifies after every turn and won't let the session stop early. That's the belt to this skill's braces.
