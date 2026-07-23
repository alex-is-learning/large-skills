# Third-party skills worth installing

Skills are folders containing a `SKILL.md` file. Claude Code loads any skill placed in `~/.claude/skills/` and you invoke it by typing `/skill-name` (or Claude invokes it itself when the description matches your request). Official docs: https://code.claude.com/docs/en/skills — and for CLAUDE.md memory files, https://code.claude.com/docs/en/memory

To install a skill from a repo, the simplest route is to tell Claude Code:

```
Clone <repo-url> to a temporary folder and copy the <skill-name> skill
into ~/.claude/skills/. Then show me what it does.
```

## Matt Pocock's skills

https://github.com/mattpocock/skills (MIT)

A large, well-built collection. Highlights for non-programmers:

- **grill-me** — Claude interviews you relentlessly about a plan before you commit to it. Excellent for stress-testing an offer, a pitch, or a decision, not just code.
- **wayfinder** — plans a chunk of work too big for one session as a map of small investigation tickets, then works through them.
- **writing-great-skills** — teaches Claude to write good new skills, which is how a collection like this one grows.

The engineering suite (to-spec, to-tickets, triage, implement, tdd) is aimed at software projects — worth it later if you start maintaining real tools.

## Already included in this repo (with thanks)

- **i-have-adhd** by Ayoub Ghriss — https://github.com/ayghri/i-have-adhd — shapes every reply so an ADHD brain can act on it: lead with the next action, number the steps, restate state, no preamble. Copied into `skills/i-have-adhd/`.
- **simple-english** by AminBlg — https://github.com/AminBlg/SimpleEnglish — rewrites technical text to the ASD-STE100 Simplified Technical English rules. Copied into `skills/simple-english/`.

See `CREDITS.md` for licences.
