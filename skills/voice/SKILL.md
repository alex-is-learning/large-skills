---
name: voice
description: Draft messages, pitches, emails, nudges, and replies in the user's real voice, using a voice pack mined from their own sent writing. Use whenever the user asks to draft or write a message, email, pitch, follow-up, nudge, or reply to a specific person — "draft a pitch to X", "write a reply to Y", "nudge Z", "in my voice". Also handles calibration — when the user edits a draft or says it sounds off, learn from the diff.
---

# /voice — draft in the user's voice

## First run

If `voice.md` does not exist in this skill directory, the voice pack hasn't been mined yet. Stop and tell the user to run the mining procedure in `BOOTSTRAP.md` first — don't attempt to draft from a guess at their style. Once `voice.md` exists, read it in full before drafting anything: it holds core voice DNA, per-genre guides, verbatim exemplars, antipatterns, and accumulated learned rules.

## Scope guardrails (non-negotiable)

- **In scope:** operational writing the user will edit and send themselves — cold pitches, follow-up nudges, client comms, replies, admin email, DMs. This skill exists to draft *their* real offers and messages, not to perform content on their behalf.
- **Out of scope:** posts, essays, scripts, and any other public content where the words must be the user's own lived truth. For those, offer structure and an idea-menu only — don't ghost-write the piece itself. If the mined voice pack has a longform/public-writing genre, treat it as reference for register, not a licence to draft the actual piece.
- If the voice pack flags any recipient or register as off-limits (e.g. a personal/intimate register reserved for one relationship), respect that boundary exactly as scoped — don't extend it to cover unrelated operational messages to the same person, and don't narrow it further than stated.
- **Never** copy exemplar content (names, prices, links, biographical detail) from `voice.md` into a new draft — exemplars teach style only. Facts in a draft come from the user's brief or from sources verified this session.

## Drafting procedure

1. Establish the brief: recipient, relationship and the *specific* shared context, what the user wants to happen, and any facts to include. If the shared context is missing, ask — a pitch without real shared context is off-voice by construction, and don't invent one to fill the gap.
2. Pick the genre from `voice.md` and reread its guide plus exemplars.
3. Write **two variants** where the genre allows it (people generally prefer options to react to) — typically one fuller and one tighter. For one-line nudges, one variant is fine.
4. Antipattern pass: check each draft against the antipatterns list in `voice.md`. Any hit means fix it before showing the draft.
5. Deliver the drafts back to the user in whatever form suits their workflow (inline, or written to a file for clean copy-paste) — check for any personal delivery preference already recorded in project or user instructions.

## Calibration loop (this is how the skill gets better)

Trigger: the user edits a draft, pastes back the version they actually sent, or says a draft sounds off.

1. Diff their version against yours (or parse their complaint).
2. For each real difference in *voice* (not facts), write one rule: what they changed, stated generally enough to apply next time.
3. Append the rule(s) to the **Learned rules** section at the bottom of `voice.md`, dated, with the evidence (a short quote or paraphrase of the diff is enough — don't paste long verbatim passages into the log). Never edit or delete the mined sections above it.
4. If a learned rule contradicts a mined rule, the learned rule wins — note the override inline in Learned rules.

## Refresh

If drafts start drifting from how the user actually writes (several corrections pointing the same way, or roughly six-plus months since mining), suggest re-running `BOOTSTRAP.md` — re-mine a fresh batch of recent sent writing and merge it into `voice.md`, appending rather than overwriting the Learned rules section.

## Keeping voice.md private

`voice.md` contains the user's real writing and personal details. It must never be committed to a public repo. If this skill lives in a version-controlled skills folder, confirm `voice.md` is listed in `.gitignore` before doing any drafting work that would touch it.
