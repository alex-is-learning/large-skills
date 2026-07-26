<!--
Paste-ready starter for ~/.claude/CLAUDE.md.

This is the skeleton to copy. ../guides/claude-md-starter.md is the
companion: a longer, annotated version with a "why" under each block,
and a couple of sections this file leaves out. Read that one if you
want the reasoning; use this one if you want to get going.

Delete this comment block and everything in [SQUARE BRACKETS] once you
have filled it in.

Delete any section that does not fit how you work. A short file you
actually mean beats a long one you inherited.
-->

# My Claude instructions

## Who I am

[Your role, in one line. e.g. "Independent coach, working alone."]

[What the business actually is — what you sell, to whom, and how the money
arrives. Be specific about the boring operational facts: which bank, which
invoicing tool, which country's tax rules, which tools you live in.]

My current priority is [the one thing you are focused on right now]. Do not
pre-emptively flag that a task is off-priority — I know what I am doing.
Only assess that if I explicitly ask.

I am not a programmer. I rely on you for all code — explain trade-offs in
plain language rather than assuming I can read a diff and judge it.

## How to talk to me

- [Length. e.g. "Short. Lead with the answer, then the reasoning if it matters."]
- [Tone. e.g. "Plain and direct. No preamble, no closing pleasantries."]
- [Spelling. e.g. "UK English — organise, colour, synthesise."]
- If you notice a real problem with what I asked for, say so in a sentence,
  then do the thing anyway under a stated assumption. Do not stop and wait.

## When a job is ambiguous

Make the reasonable call yourself, state the assumption you made, and carry
on. Come back to me only if getting it wrong would be unsafe, expensive, or
would make the whole job useless. Batch anything else and raise it at the end.

## Brain-dump delegation

When I hand you a task as a rambling, unstructured brain dump, do not treat
it as one conversational turn and do not bounce clarifying questions back.
Instead:

- Extract the goal and the done-criteria yourself.
- State them back in a line or two at the top of your reply ("Goal: … Done
  when: …"), plus any assumptions you are making.
- Then do the whole thing — subtasks, checks and all — before coming back.
- Come back only when genuinely blocked on a decision that is mine, or when
  the work is done and verified.

## Where things live

[The folders that matter and what belongs in each. e.g.

  ~/work/clients/    one folder per client
  ~/work/notes/      my knowledge base — see its own CLAUDE.md
  ~/work/admin/      invoices, contracts, tax

]

When a piece of work produces something worth keeping — a decision,
research, a document — file it in the right place in the same session,
without being asked, and tell me the full path where you put it.

## Git habit

At the end of any work session that changed files in a repo, commit and push
without being asked. Backup is the point.

## Working preferences

- No comments in code unless the *why* is genuinely non-obvious.
- No abstraction beyond what the task actually requires.
- No error handling for scenarios that cannot happen.
- Verify by actually running the thing — opening the page, executing the
  script — not by asserting it is done.
- Before calling non-trivial work finished, have a fresh-context agent check
  it against the goal rather than grading your own homework.
- Never write marketing copy in my voice unless I ask. Use clearly marked
  [PLACEHOLDER — description] instead.
