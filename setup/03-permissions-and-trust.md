# Permissions and trust

The moment Claude can change files on your machine, you have a new question to answer: what may it do without asking you first?

There is no correct answer, but there is a correct order. Start restricted, loosen deliberately as you learn what it actually does. The common failure is the opposite — turning everything off on day three because the prompts are annoying, and then having no idea what is happening on your own computer.

## Why bother

- **The prompts are how you learn what it does.** For the first fortnight, every "may I run this?" is a free lesson in what Claude is actually doing on your behalf.
- **Some things should never be automatic.** Reading a file with your bank credentials in it. Deleting a folder. Sending an email. You want those to stop and ask, permanently, regardless of how comfortable you get.
- **You can undo a bad edit. You cannot undo a sent email.** The rules should be strictest where reversal is hardest, not where the risk feels highest.

## How the rules work

Claude Code reads permission rules from a settings file at `~/.claude/settings.json`. Three kinds of rule, checked in this order:

1. **deny** — never, no prompt, no override.
2. **ask** — always stop and ask, even if a broader rule would have allowed it.
3. **allow** — go ahead without asking.

First match wins, and `deny` beats everything. So you can allow a whole category and still carve out the dangerous parts.

There is also a **default mode** for anything no rule covers:

| Mode | What it does |
|---|---|
| `default` | Asks the first time it wants to use each kind of tool. Start here. |
| `acceptEdits` | Auto-accepts file edits **and common filesystem commands — `mkdir`, `touch`, `mv`, `cp`** — in the working directory. Note the second half: moving and copying files stops asking too. The natural second step, but know what you are agreeing to. |
| `plan` | Read-only. Claude can look and propose, but change nothing. Good for "tell me what you would do". |
| `bypassPermissions` | Stops asking about almost everything. Do not start here. |

(There are a couple of other modes. These four are the ones worth knowing.)

## The starter file

The settings file lives at `~/.claude/settings.json`. That folder is hidden in Finder, so the easiest way to put a file there is to let Claude do it. In a session, paste:

```
Set up my Claude Code permissions.

1. Fetch the starter settings from
   https://raw.githubusercontent.com/alex-is-learning/large-skills/main/starter/settings.json
2. If I already have a file at ~/.claude/settings.json, show me what is
   in it and merge rather than overwrite — do not lose anything I have.
   If I do not have one, create it with the starter contents.
3. Show me the final file and explain each rule in one line.
4. Run `claude doctor` and confirm it reports no settings errors.
```

It sets `default` mode. It pre-clears the things you do not want to be asked about forty times a day — reading and searching files, looking things up on the web, and a handful of read-only git commands. It makes pushing to GitHub always ask. And it blocks reading credentials files outright.

**One honest caveat about the block list.** The rules that deny *reading* credentials files are reliable — they are matched on file paths. The rules that try to block dangerous *commands* are not, and should not be relied on: a pattern like `rm -rf` does not catch `rm -fr`, or a delete run from inside a longer command. Treat those as a speed bump, not a fence. The real protection against a destructive command is that you are being asked before it runs, and that your work is backed up.

You can also manage these from inside a session with `/permissions`, which lists every active rule and where it came from. Use it when you cannot work out why something is or is not asking.

## Loosening it, later

After a couple of weeks, the prompts on file edits will be pure friction — you will be reading the diff anyway. Switch `defaultMode` to `acceptEdits` and leave everything else.

**A note on the mode that skips everything.** There is a mode, and an equivalent command-line flag, that turns off essentially all prompting. Plenty of experienced people run this way. It is a reasonable choice *if* every folder Claude touches is backed up and version-controlled, so that any mistake is recoverable in a command. It is a bad choice before that is true. Do not turn it on to stop being annoyed; turn it on when losing a folder would cost you ten minutes rather than a week.

## The macOS prompt that looks like malware

At some point macOS will show you a dialog saying something like:

> **"2.1.220" would like to access data from other apps.**

A bare version number, no app name, no icon. It looks exactly like something you should refuse.

It is legitimate. It is the Claude command-line tool asking for permission to control another application — Calendar, Finder, your browser — and macOS names it by its version number because the program lives in a folder named after its version.

The rule: **grant it if you just asked Claude to do something involving that app. Deny it if you did not.** If a prompt like this appears out of nowhere while you are not using Claude, deny it and look at what is running.

Because the tool updates itself into a new versioned folder, this prompt can reappear after an update even though you granted it before. That is expected, and irritating, and not a sign of anything wrong.

## What Claude Code does not need

You will find advice telling you to grant Full Disk Access or Accessibility to your terminal. For ordinary work — reading and writing files in a folder you opened, running commands — **you do not need to grant either.** Do not turn on machine-wide permissions to fix a problem you have not had yet.

## Check it worked

Open a session and ask it to do something your rules should block:

```
Show me the contents of the .env file in this folder.
```

In a folder with such a file, that should be refused rather than answered. If it prints the contents, your settings file is not being read — check it is at `~/.claude/settings.json` and that it is valid JSON. `claude doctor` will tell you if the file has a syntax error.

## Next

[A folder Claude can read](04-a-folder-claude-can-read.md).
