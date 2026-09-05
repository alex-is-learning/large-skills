# large-skills

A working Claude Code setup, shared. Skills, guides and patterns from several months of running a one-person business through Claude Code — pulled out, cleaned of anything personal, and packaged so someone else can start from here instead of from zero.

Built for people who are not programmers: coaches, operators, solo builders who rely on Claude for all the code.

## Start here

**If you are setting up from scratch — read [`setup/`](setup/) first.** It is an ordered install kit: three tiers, in the order that actually works, with an honest account of what has been deliberately left out. Start with [which track you are on](setup/00-which-track.md), because there are two kinds of person this gets handed to and only one of them should work through it.

The short version of that kit:

1. **Claude Code, without a terminal** — the desktop app now includes it: `setup/01-start-here.md`.
2. **Give Claude standing instructions**: `setup/02-standing-instructions.md` has the step-by-step. The paste-ready skeleton is `starter/CLAUDE.md`; the annotated version with the reasoning is `guides/claude-md-starter.md`. This is the highest-leverage file on your machine.
3. **Decide what Claude may do without asking**: `setup/03-permissions-and-trust.md`, and copy `starter/settings.json`.
4. **Back up your vault.** If you keep notes in an Obsidian-style vault, put it under git with a private GitHub repo: `guides/vault-git-setup.md`. Ten minutes, and Claude does most of it.
5. **Install the skills below**, then look at `guides/third-party-skills.md` for more.

## The skills

Copy any of these folders into `~/.claude/skills/` and invoke with `/name`. The fastest way is to tell Claude Code:

```
Clone https://github.com/alex-is-learning/large-skills to a temporary
folder and copy the skills I name into ~/.claude/skills/
```

| Skill | What it does |
|---|---|
| `bake` | Turns a rambled task into a long autonomous run: Claude extracts a checkable rubric, works in phases, verifies with a fresh-context reviewer, and only comes back when the rubric passes. Ships with a Stop-hook guard (`scripts/bake-guard.py`) that refuses to end the session while rubric lines are unticked, plus a done-notifier (sound, notification, optional email). Works under Claude Code and Codex CLI. See `skills/bake/README.md`. |
| `decks` | A locked slide-deck house style (GOV.UK blue × Tufte restraint) with a 16:9 template, paged browser viewer, and an HTML→PDF renderer. See `deck/` for it in use. |
| `voice` | Drafts messages, pitches and replies in *your* voice, from a voice pack mined from your real sent writing. Run `BOOTSTRAP.md` once to mine the pack — it stays private on your machine. |
| `co-thinker` | A second-person thinking partner: brain-dump capture, atomic-note distillation, and a regenerated "current state" across sessions on a project. Also available standalone — see its README. |
| `govuk-style` | Writes prose in GOV.UK/GDS house style: plain English, front-loaded, active voice. |
| `simple-english` | Rewrites technical text to the ASD-STE100 Simplified Technical English rules. De-slops anything. By AminBlg — see `CREDITS.md`. |
| `i-have-adhd` | Shapes every reply so an ADHD brain can act on it: next action first, numbered steps, no preamble. By Ayoub Ghriss — see `CREDITS.md`. |

## The deck

`deck/whats-inside.pdf` is a short slide deck covering this repo — made with the `decks` skill, so it doubles as a sample of the house style.

## Credits and licence

MIT. Two skills are other people's work, included under their MIT licences — details in `CREDITS.md`, which also lists the influences behind the original material.
