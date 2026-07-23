# Voice pack bootstrap — run this once

This is a one-time mining pass that turns a sample of the user's real writing into `voice.md`, the file `SKILL.md` reads before every draft. Run it again later (see "Refresh" in `SKILL.md`) to keep the pack current.

## 1. Gather the source material

Collect 30–100 pieces of the user's own **sent** writing — the more genres represented, the better the pack. Good sources: sent emails, DMs, cold pitches, client messages, invoices/logistics notes, casual replies to friends. The user can paste text directly or point at an export (a Gmail "Sent" search, a chat export, a folder of drafts).

Only use writing the user actually sent (or would send as-is) — not text they received, not text drafted for them by someone else, not AI-generated text they merely approved without editing.

## 2. Cluster by genre

Group the samples into the genres that actually show up — don't force a fixed taxonomy. Common ones: cold pitch / warm-intro outreach, follow-up nudge, client comms (invoices, logistics, pricing, updates), quick reply, longform (essays, public posts, reflective writing), casual (friends). Note any recipient or register that seems to need special handling (e.g. a relationship where a different, more personal tone applies).

## 3. Extract per genre

For each genre, pull out:

- **Voice DNA** — sentence rhythm and length, greeting and sign-off habits, characteristic phrases, punctuation habits, warmth register, how directly they ask for what they want.
- **2–4 verbatim exemplars** — real sent examples, kept word-for-word. These teach style, never facts; anything reusing exemplar content in a live draft is a bug, not a feature.
- **Antipatterns** — things the user's real writing never does. Include both personal tics (a phrasing they'd never use) and generic AI tells (hedging, over-qualifying, corporate warmth, em-dash overuse, "I hope this finds you well"-style filler) if the samples show the user avoiding them.

## 4. Write voice.md

Create `voice.md` in this skill directory with this structure:

```
# [user]'s voice pack

## Core voice DNA (cross-genre)
...

## Genre guides
### <genre 1>
### <genre 2>
...

## Antipatterns (any one of these = redraft)
...

## Exemplars (verbatim — imitate the style, never reuse the content)
### <genre> — <one-line description>, <date sent>
...

## Learned rules (calibration loop — append below, never delete mined sections above)
(leave this section empty — SKILL.md's calibration loop appends to it over time)
```

## 5. Privacy warning — read this before finishing

`voice.md` will contain the user's real names, relationships, prices, and verbatim personal or business writing. **Never commit it to a public repository.** If this skills folder is under version control, add `voice.md` to `.gitignore` in the repo root before it's ever written, and confirm the file doesn't already appear in `git status` as tracked or staged.
