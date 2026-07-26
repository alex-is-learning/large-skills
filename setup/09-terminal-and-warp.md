# Move up to the terminal: the claude command and Warp

If you started with the Claude Desktop app, you already have Claude Code — it's bundled in, no terminal required. This guide is for later, once you hit something the Desktop app can't do: running Claude unattended, on a schedule, or over SSH on another machine. It is not a day-one step. Most people never need it.

The Desktop app and the terminal tool are the same Claude Code underneath. They read the same `CLAUDE.md`, the same skills, the same connectors, the same settings. You can run both without conflict.

## Why bother

- **Unattended runs.** The terminal tool can be scripted (`claude -p "..."`) and put on a schedule — a cron job, a launchd task, a GitHub Action. The Desktop app only runs while you're sitting in front of it.
- **Pipes into other tools.** You can feed Claude's output straight into another command instead of copying and pasting it by hand.
- **Works over SSH.** If you manage a server or a second machine remotely, the terminal tool runs there. The Desktop app does not.

An unattended run looks like this — no interactive session, just one instruction in and one answer out:

```
claude -p "Summarise today's git commits in this folder"
```

That's the shape a scheduled job or a script hands to Claude: a single prompt, run without you watching.

What you give up going to a bare terminal: no visual diff review, no drag-and-drop panes, no browser preview, no built-in scheduling screen. For most day-to-day work, the Desktop app is the better surface. The terminal is the automation surface — reach for it when you specifically need one of the three things above.

## Install the CLI

You need a Pro, Max, Team, or Enterprise plan. The free claude.ai plan does not include Claude Code.

Open Terminal (Applications → Utilities → Terminal) and run:

```
curl -fsSL https://claude.ai/install.sh | bash
```

This installs to `~/.local/bin/claude`, a symlink pointing at a versioned copy of the tool. It updates itself in the background by default, so you don't need to reinstall to get new versions.

Two alternatives, if you already use one of these tools:

```
brew install --cask claude-code
```

```
npm install -g @anthropic-ai/claude-code
```

The Homebrew version does not auto-update — you'll need to run `brew upgrade claude-code` yourself from time to time. The npm version needs Node.js 22 or later.

Once it's installed, run:

```
claude
```

The first run opens your browser to sign you in. Your credentials are stored in the macOS Keychain, not in a plain-text file.

## Check it worked

```
claude --version
```

This should print a version number, something like `2.1.211 (Claude Code)`. If it doesn't, run:

```
claude doctor
```

This checks your installation and settings and tells you what's wrong, without starting a session.

## One thing that will confuse you

At some point, while Claude is doing something involving Calendar, Finder, Chrome, or another app, macOS will pop up a permission dialog titled with a bare version number — something like:

**"2.1.220" would like to access data from other apps**

It looks like malware. It isn't. macOS names the prompt after the folder the `claude` binary lives in, and that folder is named after the version number, because the tool auto-updates into a new versioned folder each time.

Grant it if you asked Claude to do something involving that app. Deny it if you didn't. Because the tool keeps auto-updating into new version folders, this prompt can reappear after an update even for an app you already approved once — that's expected, not a sign anything is wrong.

## Warp: a nicer terminal (optional)

Warp is a replacement for the built-in Terminal app. Claude Code behaves identically in either — this is polish, not a requirement. Only bother if you're already living in a terminal daily and want more visibility into what a long Claude session is doing.

```
brew install --cask warp
```

It's free with an account; there are paid tiers for heavier AI use inside Warp itself — check warp.dev/pricing, since it changes.

What it adds for Claude Code:

- **Each command is its own block.** Instead of one long scroll, every command and its output collapses into a foldable block, so you can find what happened three commands ago without scrolling past it.
- **An official plugin.** It adds OS notifications when Claude finishes a task or needs your input, plus a working/waiting status shown right on the tab.

To install the plugin, run this inside a Claude Code session in Warp:

```
/plugin install warp@claude-code-warp
```

Then restart Warp. The plugin needs `jq` installed:

```
brew install jq
```

Verdict: install Warp once you're already spending real time in a terminal and want ambient status on long-running sessions. If you only open a terminal occasionally, the built-in Terminal app is fine and there's nothing to gain by switching.
