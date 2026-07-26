# Standing instructions

One file, read at the start of every session, that tells Claude who you are and how you want it to work. It is the highest-leverage file on your machine, and almost nobody writes one.

The goal is simple: **never have to say the same thing twice.**

## Why bother

- **It removes the tax on every message.** Without it, every session starts cold, and you spend the first three exchanges re-explaining your business, your preferences, and your file layout.
- **It is where corrections go to live.** When Claude does something the wrong way and you correct it, that correction is worth nothing unless it is written down. This is where it goes.
- **It makes short instructions work.** "Draft a reply to this" produces something usable only if Claude already knows how you write, who you are writing to, and what you never say.

## Write it

The file goes at `~/.claude/CLAUDE.md`. That folder is hidden in Finder, so the least painful way to create it is to let Claude do it and interview you for the contents. In a session, paste:

```
Create my global Claude instructions file.

1. Check whether ~/.claude/CLAUDE.md already exists. If it does, show me
   what is in it and add to it rather than replacing it.
2. Use this as the shape:
   https://raw.githubusercontent.com/alex-is-learning/large-skills/main/starter/CLAUDE.md
3. Interview me to fill it in — ask me about my work, how I want you to
   reply, and where my files live. Ask one question at a time.
4. Write the file, then show it to me.
```

Answer the questions out loud and specifically. Vague answers produce a file that does nothing: "I run a consultancy" is useless, "I invoice through FreeAgent, my two biggest clients are X and Y, and I am trying to sign three more this quarter" is what makes later instructions short.

Two files back this up. **[`../starter/CLAUDE.md`](../starter/CLAUDE.md)** is the paste-ready skeleton the prompt above fetches. **[`../guides/claude-md-starter.md`](../guides/claude-md-starter.md)** is the longer version with the reasoning under each block — read that one if you want to understand why each section is there before committing to it.

Do not write it in one sitting, and do not try to be comprehensive. A good version of this file grows over months, one correction at a time. Start with three sections:

1. **Who you are** — your work, what you sell, who your clients are, what you are trying to achieve this quarter. Two paragraphs. Be specific about the boring things: which bank, which invoicing tool, which country's tax rules.
2. **How to talk to me** — length, tone, whether you want the reasoning or the answer, what to do when it is unsure. Write the rules you find yourself repeating.
3. **Where things live** — the folders that matter, and what belongs in each. This one pays for itself the first time you say "file that somewhere sensible" and it goes to the right place.

## The section people miss

Add a rule about **what to do when a job is ambiguous**. The default behaviour is to come back and ask, which sounds helpful and is in practice the main reason a five-minute job becomes a forty-minute conversation.

Something like:

```
When a task is ambiguous, make the reasonable call yourself, state the
assumption you made, and carry on. Come back to me only if getting it
wrong would be unsafe, expensive, or would make the whole job useless.
Batch anything else and raise it at the end.
```

This one line changes the character of the tool more than any other.

## Two other places instructions can live

- **Per-project.** A `CLAUDE.md` inside a specific folder applies only to work in that folder. Use it for facts about that project — where its data lives, its conventions, its gotchas. Your global file stays about you.
- **Memory.** Claude Code keeps a set of small files of accumulated facts and corrections, with an index it reads each session. You do not write these by hand — you say *"remember that"* and it files one. Treat it as the layer below your CLAUDE.md: CLAUDE.md is the rules you chose, memory is the things it learned. Ask it to show you the index occasionally, because things get filed there that you would not have chosen to keep.

## Check it worked

Start a new session in any folder and ask:

```
Without looking anything up, tell me what you know about me and
how I want you to work.
```

If it comes back with your business, your preferences and your folder layout, the file is being read. If it comes back generic, it is in the wrong place — it belongs at `~/.claude/CLAUDE.md`.

## Next

[Permissions and trust](03-permissions-and-trust.md).
