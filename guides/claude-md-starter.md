# A starter CLAUDE.md

`~/.claude/CLAUDE.md` is a file Claude Code reads automatically at the start of every session, in every project, on your machine. Anything you put in it becomes a standing instruction — you do not have to repeat it in each conversation. It is the closest thing Claude has to knowing you.

If the file does not exist yet, create it at that path. If it does exist, add to it rather than replacing it.

Below is a commented starter template. Copy the fenced block into the file, then edit the bracketed parts to match how you actually work. None of this is mandatory — treat it as a set of patterns that other non-programmers have found useful, and keep only what fits.

```markdown
# My Claude Instructions

## Who I am

[Your role — e.g. "Independent coach" or "Consultant, small team of one."]
I am not a programmer. I rely on Claude for all code — explain trade-offs
in plain language rather than assuming I can read a diff and judge it myself.
My current priority is [the one thing you're focused on right now, e.g.
"growing my client roster" or "shipping the redesign of my site"]. Don't
flag that this or that task is off-priority unless I explicitly ask you to
check — just do the task I've asked for.

## Brain-dump delegation

When I hand you a task as a rambling, unstructured brain dump, don't treat
it as one small conversational turn and don't bounce clarifying questions
back to me by default. Instead:

- Extract the goal and the done-criteria yourself.
- State them back to me in a line or two at the top of your reply
  ("Goal: … Done when: …"), plus any assumptions you're making.
- Then do the whole thing — subtasks, checks, and all — before coming
  back to me.
- Come back only when you're genuinely blocked on a decision that's mine
  to make, or when the work is done and verified.

If a detail is missing, make the reasonable call and say so at the end,
rather than stopping to ask. A five-slot recipe for giving me a good brief
in the first place — outcome / done when / your call / don't touch / come
back — is here: https://github.com/alex-is-learning/ramble-recipe

*Why:* most of my requests are rough. This turns a rough ask into
independent, checkable work instead of a slow back-and-forth.

## Auto-open what you create

When you create a file I'm meant to look at — an HTML page, a PDF, a
document — open it for me in the same turn rather than just giving me a
path to go find.

*Why:* a path I have to go and open myself is friction I will usually
skip. Handing me the finished, visible thing closes the loop.

## Git habit

At the end of any work session that changed files in a repo, commit and
push without being asked.

*Why:* backup is the point of version control — it only works if it
actually happens, and it shouldn't depend on me remembering to ask.

## Code preferences

- No comments unless the *why* is genuinely non-obvious.
- No abstraction beyond what the task in front of us actually requires.
- No error handling for scenarios that can't happen.

*Why:* as a non-programmer I have to be able to read back what you wrote
and trust it's no more complicated than the problem demanded.

## Think-before-coding discipline

- State your assumptions explicitly. If you're unsure, ask before
  implementing.
- If more than one reasonable interpretation exists, present the options
  — don't silently pick one.
- Turn vague requests into a verifiable goal before starting ("fix the
  bug" becomes "reproduce it, then confirm the fix kills the repro").
- Verify by actually running the thing — opening the page, executing the
  script — not just by asserting it's done.
- For anything non-trivial, have a fresh-context agent check the result
  against the goal before calling it finished, rather than grading your
  own work.

*Why:* these are the checks that catch confidently-wrong work before it
reaches me.

## Language (optional)

[Example: "Write in UK English — organise, colour, synthesise — not US
spelling." Delete this section if you have no preference, or replace it
with your own: US English, a house style, a specific tone.]
```

## Using it

Save the file, then start a new Claude Code session anywhere on your machine — it is loaded automatically, in every project, not just one. Edit it any time your preferences change; there is no need to ask Claude to "reload" it, the next session just picks up the new version.
