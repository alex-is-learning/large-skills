# Skills

A skill is a job you do repeatedly, written down once, so that afterwards you invoke it by name instead of re-explaining it.

If you have ever found yourself typing a long, careful instruction for the third time — the same structure, the same rules, the same output shape — that instruction should have been a skill after the second time.

## Why bother

- **The instruction gets better over time.** A prompt you retype is a prompt that degrades. A file you edit is a prompt that improves, permanently, for every future use.
- **They compose with everything else.** A skill can read your knowledge base, use your connectors, and follow your standing instructions. It is not a snippet — it is a procedure.
- **You stop needing to remember how.** The good ones encode the *method*, not just the request: what to check first, what order to do things in, what "done" means.

## How they work

A skill is a folder in `~/.claude/skills/` containing a file called `SKILL.md`. The top of that file has a name and a description. The rest is instructions, in plain English.

Once it exists, you invoke it by typing `/` and the name. The description matters more than you would expect: it is how Claude decides whether a skill is relevant to what you just asked, so write it as "use this when…", not as a title.

## Install the ones in this repo

The skills in [`../skills/`](../skills/) are ready to use. The fastest way is to hand the job to Claude:

```
Clone https://github.com/alex-is-learning/large-skills to a temporary
folder, then copy these skills into ~/.claude/skills/:

<LIST THE ONES YOU WANT>

Then tell me what the invocation name of each one is.
```

Start with two, not seven. Skills you never invoke are clutter, and a long `/` menu makes it harder to find the ones you use.

**Which two.** If you are not sure: `bake` (hand over a long job and let it run to a finish, rather than supervising it step by step) and `govuk-style` (make anything you write plainer). Those two are useful to almost everybody. The rest are worth reading the table in the [main README](../README.md) for.

## Write your own

The best skills are the ones nobody else could have written for you, because they encode how *you* do a thing. The way to get one is not to sit down and write it. It is to notice, at the end of a job that went well, that you would want it done that way again — and then say so:

```
That worked. Turn what you just did into a skill I can invoke by name,
so it happens the same way next time. Include the bits I corrected you
on. Put it in ~/.claude/skills/ and tell me what to type to run it.
```

Then use it, and each time it does something slightly wrong, correct the file rather than the conversation.

## A note on what belongs in one

Skills are for **procedures**, not facts. Where things live, what your business does, how you like replies formatted — that is [standing instructions](02-standing-instructions.md), which apply to everything. A skill is a thing with steps, a shape of output, and a definition of done.

If you find yourself writing a skill that is mostly background information, it belongs in your `CLAUDE.md` instead.

## Check it worked

Type `/` in a session. Your installed skills should appear in the list by name. Invoke one and see whether it does something recognisably different from the same request asked plainly.

## Next

[Text expansion](07-text-expansion.md), or skip to [the terminal](09-terminal-and-warp.md) if you want Claude running on a schedule.
