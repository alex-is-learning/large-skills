# The nerd tier

Things that are genuinely good, that this kit deliberately does not recommend, with the reason for each.

The reason to write this down rather than quietly omit it: if you see someone's setup and it has these in it, you should know they are not load-bearing. People new to this tend to copy the visible layer — the tiling window manager, the dotfiles, the receipt printer — and skip the boring layer that actually does the work. Then it does not work, and they conclude the whole thing was hype.

The rule of thumb for everything below: **the payoff is real but small, and it is paid for in weeks of clumsiness.** That is a fine trade if you enjoy the clumsiness. It is a terrible trade if you are doing this to get your afternoons back.

## Tiling window managers

*(AeroSpace, yabai, Amethyst)*

Every window keyboard-addressable, arranged automatically, no mouse. It is genuinely lovely.

**Why it is excluded:** it changes how your entire computer behaves, on day one, before you have got any value from the actual thing you installed. It is also the single most likely item on this list to make you feel stupid in front of someone else's screen share. If you want it, install it a month *after* everything else, when nothing else is new.

## Vim keybindings

In the terminal, in your editor, in your notes app.

**Why it is excluded:** the learning curve is measured in weeks and the payoff is editing speed — which is not your bottleneck. Your bottleneck is deciding what to write. Nobody has ever failed to build a business because they moved the cursor with arrow keys.

## Keyboard remapping

*(Karabiner-Elements: caps lock as escape, per-app key overrides)*

**Why it is excluded:** it is invisible, per-machine, and breaks in confusing ways. The one exception worth making is remapping caps lock to something useful, because caps lock is a wasted key — but do that from macOS keyboard settings, not from a remapping tool.

## Hooks

Scripts that fire automatically around Claude's actions — before a tool runs, when a session ends, when it needs your attention.

**Why it is excluded:** hooks are the most powerful thing in the configuration and the easiest to break your setup with, because a badly written one fails silently and you spend an afternoon wondering why nothing works. They are also only reachable from the command-line tool, so they are behind [tier 2](09-terminal-and-warp.md) anyway.

Worth knowing they exist. The genuinely good use is a notification when a long job finishes, so you can walk away from it. Come back to this once you have jobs long enough to walk away from.

## Running Claude on a schedule

Automations that fire at 7am and leave you a briefing.

**Why it is not in tier 1 (but is worth having eventually):** this is the highest-payoff thing on this page and the one most worth graduating to. It is excluded from the early tiers only because a scheduled job that runs unattended needs you to already trust what Claude does when you are watching. Build the trust first, then automate. Also, unattended jobs are where macOS permission problems actually bite — see the note in [permissions](03-permissions-and-trust.md).

## Building your own small apps

Local tools — a personal CRM, a dashboard, a reader — each built by describing it rather than coding it.

**Why it is excluded:** because a Google Sheet usually would have worked. This is the most enjoyable thing in the whole stack and the easiest place to lose a fortnight to something that was never on the critical path. It is genuinely available to a non-programmer now, which is exactly why it needs a warning rather than an invitation.

If you do it, the test is: *would I still want this if I had to pay someone £2,000 to build it?* If no, use the spreadsheet.

## Hardware

A thermal receipt printer, an e-reader in the pipeline, a Raspberry Pi on the shelf, a spare laptop running Linux.

**Why it is excluded:** none of it is a prerequisite for anything, and each piece is a small ongoing maintenance obligation. The one idea worth stealing without the hardware: **output that is not on a screen you can close.** Paper, or a phone notification you have to dismiss deliberately, beats a dashboard you are supposed to remember to look at.

## What is not on this page

Everything in tiers 1 and 2. If you are choosing between reading this page and writing your standing instructions, write the standing instructions. This page is the fun part, and the fun part is not the part that works.
